"""Inspeciona clusters semânticos dos vetores já gravados no Qdrant.

Este script é somente de leitura no Qdrant. Ele não gera embeddings nem
altera payloads ou a configuração da collection.
"""

from __future__ import annotations

import csv
import sys
from pathlib import Path
from typing import Any

import numpy as np
from qdrant_client import QdrantClient

PROJECT_ROOT = Path(__file__).resolve().parents[1]
if str(PROJECT_ROOT) not in sys.path:
    sys.path.insert(0, str(PROJECT_ROOT))

from src.config import get_config


COLLECTION_NAME = "cancer_esofago_corpus_v1"
EXPECTED_POINTS = 8_095
MIN_CLUSTERS = 5
MAX_CLUSTERS = 15
REPRESENTATIVES_PER_CLUSTER = 15
RANDOM_SEED = 42
OUTPUT_DIR = PROJECT_ROOT / "outputs/cancer_esofago_visualizations"


def dense_vector(point: Any) -> list[float]:
    vector = getattr(point, "vector", None)
    if isinstance(vector, dict):
        vector = vector.get("dense") or vector.get("")
        if vector is None:
            vector = next(
                (value for value in getattr(point, "vector", {}).values()
                 if isinstance(value, list)),
                None,
            )
    if not isinstance(vector, list) or not vector:
        raise ValueError(f"Ponto {getattr(point, 'id', '<desconhecido>')} não tem vetor dense")
    return vector


def payload_text(payload: dict[str, Any]) -> str:
    for key in ("content", "pageContent", "text"):
        value = payload.get(key)
        if value is not None:
            return str(value)
    raise ValueError("Payload sem texto; esperadas as chaves content, pageContent ou text")


def payload_pdf(payload: dict[str, Any]) -> str:
    for key in ("source_pdf", "file_name_safe", "file_name", "source"):
        value = payload.get(key)
        if value is not None:
            return str(value)
    return "PDF desconhecido"


def load_points(client: QdrantClient) -> tuple[np.ndarray, list[dict[str, Any]]]:
    points: list[Any] = []
    offset: Any = None
    while True:
        batch, offset = client.scroll(
            collection_name=COLLECTION_NAME,
            offset=offset,
            limit=256,
            with_payload=True,
            with_vectors=["dense"],
        )
        points.extend(batch)
        if offset is None:
            break

    if len(points) != EXPECTED_POINTS:
        raise RuntimeError(
            f"Esperados {EXPECTED_POINTS} pontos, mas a collection retornou {len(points)}."
        )

    chunk_points = [
        point for point in points if any(
            key in (point.payload or {}) for key in ("content", "pageContent", "text")
        )
    ]
    if not chunk_points:
        raise ValueError("Nenhum ponto com texto de chunk foi encontrado.")

    vectors = np.asarray([dense_vector(point) for point in chunk_points], dtype=np.float64)
    norms = np.linalg.norm(vectors, axis=1)
    if not np.all(np.isfinite(vectors)) or np.any(norms == 0):
        raise ValueError("Há vetores não finitos ou nulos na collection.")
    vectors /= norms[:, None]

    records = []
    for point in chunk_points:
        payload = dict(point.payload or {})
        records.append(
            {
                "pdf": payload_pdf(payload),
                "chunk_index": payload.get("chunk_index", 0),
                "text": payload_text(payload),
            }
        )
    return vectors, records


def kmeans(vectors: np.ndarray, cluster_count: int) -> tuple[np.ndarray, np.ndarray]:
    rng = np.random.default_rng(RANDOM_SEED + cluster_count)
    centers = np.empty((cluster_count, vectors.shape[1]), dtype=np.float64)
    centers[0] = vectors[rng.integers(vectors.shape[0])]
    closest_distance = np.full(vectors.shape[0], np.inf)
    for index in range(1, cluster_count):
        closest_distance = np.minimum(
            closest_distance,
            1.0 - vectors @ centers[index - 1],
        )
        probabilities = np.maximum(closest_distance, 0.0)
        total = probabilities.sum()
        chosen = (
            rng.choice(vectors.shape[0], p=probabilities / total)
            if total > 0
            else rng.integers(vectors.shape[0])
        )
        centers[index] = vectors[chosen]

    labels = np.full(vectors.shape[0], -1, dtype=np.int32)
    for _ in range(100):
        distances = 1.0 - vectors @ centers.T
        new_labels = np.argmin(distances, axis=1)
        if np.array_equal(labels, new_labels):
            break
        labels = new_labels
        for cluster in range(cluster_count):
            members = vectors[labels == cluster]
            if len(members) == 0:
                centers[cluster] = vectors[rng.integers(vectors.shape[0])]
                continue
            center = members.mean(axis=0)
            centers[cluster] = center / np.linalg.norm(center)
    return labels, centers


def silhouette_score(vectors: np.ndarray, labels: np.ndarray, cluster_count: int) -> float:
    cluster_sizes = np.bincount(labels, minlength=cluster_count).astype(np.float64)
    if np.any(cluster_sizes < 2):
        return -1.0
    cluster_sums = np.vstack(
        [vectors[labels == cluster].sum(axis=0) for cluster in range(cluster_count)]
    )
    mean_distances = 1.0 - (vectors @ cluster_sums.T) / cluster_sizes
    own = labels
    own_distances = (
        mean_distances[np.arange(len(labels)), own] * cluster_sizes[own]
        / (cluster_sizes[own] - 1.0)
    )
    other_distances = mean_distances.copy()
    other_distances[np.arange(len(labels)), own] = np.inf
    nearest_other = np.min(other_distances, axis=1)
    scores = (nearest_other - own_distances) / np.maximum(
        own_distances, nearest_other
    )
    return float(np.mean(scores))


def write_outputs(
    records: list[dict[str, Any]],
    labels: np.ndarray,
    representatives: dict[int, list[int]],
) -> None:
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
    cluster_path = OUTPUT_DIR / "study_clusters.csv"
    with cluster_path.open("w", encoding="utf-8", newline="") as handle:
        writer = csv.DictWriter(
            handle, fieldnames=["cluster", "PDF", "chunk_index", "texto do chunk"]
        )
        writer.writeheader()
        for record, cluster in zip(records, labels):
            writer.writerow(
                {
                    "cluster": int(cluster),
                    "PDF": record["pdf"],
                    "chunk_index": record["chunk_index"],
                    "texto do chunk": record["text"],
                }
            )

    summary_path = OUTPUT_DIR / "study_clusters_summary.csv"
    fields = ["cluster", "quantidade de chunks", "quantidade de PDFs"] + [
        f"texto representativo {index}"
        for index in range(1, REPRESENTATIVES_PER_CLUSTER + 1)
    ]
    with summary_path.open("w", encoding="utf-8", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=fields)
        writer.writeheader()
        for cluster in sorted(representatives):
            indexes = representatives[cluster]
            row: dict[str, Any] = {
                "cluster": cluster,
                "quantidade de chunks": int(np.sum(labels == cluster)),
                "quantidade de PDFs": len(
                    {records[index]["pdf"] for index in np.flatnonzero(labels == cluster)}
                ),
            }
            for position in range(REPRESENTATIVES_PER_CLUSTER):
                row[f"texto representativo {position + 1}"] = (
                    records[indexes[position]]["text"] if position < len(indexes) else ""
                )
            writer.writerow(row)


def main() -> int:
    config = get_config()
    client = QdrantClient(
        url=f"http://{config.QDRANT_HOST}:{config.QDRANT_PORT}",
        api_key=config.QDRANT_API_KEY,
        timeout=120,
        prefer_grpc=False,
        check_compatibility=False,
    )
    vectors, records = load_points(client)
    print(f"Pontos lidos na collection: {EXPECTED_POINTS}")
    print(f"Chunks clusterizados: {len(records)}")
    print(f"Dimensão dos vetores dense: {vectors.shape[1]}")

    candidates: list[tuple[float, int, np.ndarray, np.ndarray]] = []
    for cluster_count in range(MIN_CLUSTERS, MAX_CLUSTERS + 1):
        labels, centers = kmeans(vectors, cluster_count)
        score = silhouette_score(vectors, labels, cluster_count)
        candidates.append((score, cluster_count, labels, centers))
        print(f"K={cluster_count}: silhouette={score:.6f}")

    score, cluster_count, labels, centers = max(candidates, key=lambda item: item[0])
    representatives: dict[int, list[int]] = {}
    for cluster in range(cluster_count):
        member_indexes = np.flatnonzero(labels == cluster)
        distances = 1.0 - vectors[member_indexes] @ centers[cluster]
        order = np.argsort(distances)[:REPRESENTATIVES_PER_CLUSTER]
        representatives[cluster] = member_indexes[order].tolist()

    write_outputs(records, labels, representatives)
    print(f"\nK escolhido: {cluster_count} (silhouette={score:.6f})")
    print("Distribuição dos clusters:")
    for cluster in range(cluster_count):
        print(f"  Cluster {cluster}: {int(np.sum(labels == cluster))} chunks")
        print("  Textos representativos:")
        for position, index in enumerate(representatives[cluster], 1):
            text = " ".join(records[index]["text"].split())
            print(f"    {position:02d}. {text}")
    print(f"\nArquivos gerados:\n  {OUTPUT_DIR / 'study_clusters.csv'}")
    print(f"  {OUTPUT_DIR / 'study_clusters_summary.csv'}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
