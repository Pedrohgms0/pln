"""Divide uma collection Qdrant em collections por ``study_group``.

Por padrão, este script faz somente a contagem dos pontos. A operação de
criação/cópia só é permitida com ``--execute`` e um arquivo JSON fornecido por
``--expected-counts`` contendo as contagens previamente conferidas.
"""

from __future__ import annotations

import argparse
import json
import sys
from collections import Counter
from pathlib import Path
from typing import Any, Iterator

from qdrant_client import QdrantClient
from qdrant_client.models import Distance, PointStruct, VectorParams

PROJECT_ROOT = Path(__file__).resolve().parents[1]
if str(PROJECT_ROOT) not in sys.path:
    sys.path.insert(0, str(PROJECT_ROOT))

from src.config import get_config


SOURCE_COLLECTION = "cancer_esofago_corpus_v1"
BATCH_SIZE = 256
GROUP_COLLECTIONS = {
    0: "cancer_esofago_group_00_barrett",
    1: "cancer_esofago_group_01_apoptose",
    2: "cancer_esofago_group_02_diagnostico",
    3: "cancer_esofago_group_03_pre_textual",
    4: "cancer_esofago_group_04_metodos",
    5: "cancer_esofago_group_05_clinico",
    6: "cancer_esofago_group_06_cirurgia",
    7: "cancer_esofago_group_07_endoscopia",
    8: "cancer_esofago_group_08_metodologia",
    9: "cancer_esofago_group_09_funcional",
    10: "cancer_esofago_group_10_estadiamento",
    11: "cancer_esofago_group_11_epidemiologia",
    12: "cancer_esofago_group_12_nutricao",
}
GROUP_LABELS = {
    0: "Esôfago de Barrett, metaplasia intestinal, rastreamento e vigilância",
    1: "Apoptose, p53, bax, citocromo c, caspases, Ki-67 e imunoexpressão",
    2: "Introdução geral, epidemiologia, diagnóstico e prognóstico do câncer de esôfago",
    3: "Agradecimentos, créditos, colaboradores e elementos pré-textuais de teses",
    4: "Materiais e métodos laboratoriais, histologia, imunohistoquímica e impedância",
    5: "Tabelas clínicas, características dos pacientes, tabagismo, etilismo e dados nutricionais",
    6: "Cirurgia, esofagectomia, reconstrução, complicações e resultados pós-operatórios",
    7: "Endoscopia, lesões superficiais, NBI, Lugol e cromoscopia",
    8: "Ética em pesquisa, metodologia, medicina baseada em evidências e recomendações",
    9: "Distúrbios funcionais do esôfago, refluxo, disfagia e estudos manométricos",
    10: "Estadiamento, neoadjuvância, radioterapia, cuidados paliativos e sobrevida",
    11: "Epidemiologia brasileira, mortalidade, internações e distribuição sociodemográfica",
    12: "Nutrição, perda de peso, ingestão alimentar e estado nutricional durante o tratamento",
}
LABEL_TO_GROUP = {label: number for number, label in GROUP_LABELS.items()}


def build_client() -> QdrantClient:
    config = get_config()
    return QdrantClient(
        url=f"http://{config.QDRANT_HOST}:{config.QDRANT_PORT}",
        api_key=config.QDRANT_API_KEY,
        timeout=120,
        prefer_grpc=False,
        check_compatibility=False,
    )


def iter_points(client: QdrantClient, *, with_vectors: bool) -> Iterator[Any]:
    offset: Any = None
    while True:
        points, offset = client.scroll(
            collection_name=SOURCE_COLLECTION,
            offset=offset,
            limit=BATCH_SIZE,
            with_payload=True,
            with_vectors=["dense"] if with_vectors else False,
        )
        yield from points
        if offset is None:
            return


def group_number(value: Any) -> int | None:
    if isinstance(value, bool):
        return None
    if isinstance(value, int) and value in GROUP_COLLECTIONS:
        return value
    if isinstance(value, str) and value.strip().isdigit():
        number = int(value.strip())
        if number in GROUP_COLLECTIONS:
            return number
    if isinstance(value, str):
        return LABEL_TO_GROUP.get(value.strip())
    return None


def count_points(client: QdrantClient) -> tuple[Counter[int], int, int]:
    counts: Counter[int] = Counter()
    none_count = 0
    invalid_count = 0
    for point in iter_points(client, with_vectors=False):
        value = (point.payload or {}).get("study_group")
        number = group_number(value)
        if number is None:
            if value is None:
                none_count += 1
            else:
                invalid_count += 1
            continue
        counts[number] += 1
    return counts, none_count, invalid_count


def load_expected_counts(path: Path) -> dict[int, int]:
    with path.open(encoding="utf-8") as handle:
        raw = json.load(handle)
    if not isinstance(raw, dict):
        raise ValueError("O arquivo de contagens esperadas deve ser um objeto JSON.")
    expected: dict[int, int] = {}
    for key, value in raw.items():
        number = group_number(key)
        if number is None or not isinstance(value, int) or value < 0:
            raise ValueError(f"Contagem inválida para study_group={key!r}.")
        expected[number] = value
    missing = set(GROUP_COLLECTIONS) - set(expected)
    if missing:
        raise ValueError(f"Contagens ausentes para os grupos: {sorted(missing)}")
    return expected


def dense_vector_config(client: QdrantClient) -> VectorParams:
    info = client.get_collection(SOURCE_COLLECTION)
    vectors = info.config.params.vectors
    if isinstance(vectors, dict):
        dense = vectors.get("dense")
    else:
        dense = vectors
    if dense is None:
        raise RuntimeError("A collection original não possui configuração dense.")
    size = getattr(dense, "size", None)
    distance = getattr(dense, "distance", None)
    if size != 1536 or distance != Distance.COSINE:
        raise RuntimeError(
            f"Configuração dense inesperada: size={size!r}, distance={distance!r}; "
            "esperado size=1536 e COSINE."
        )
    return VectorParams(size=size, distance=distance)


def copy_points(
    client: QdrantClient,
    counts: Counter[int],
) -> None:
    batches: dict[int, list[PointStruct]] = {number: [] for number in GROUP_COLLECTIONS}
    for point in iter_points(client, with_vectors=True):
        number = group_number((point.payload or {}).get("study_group"))
        if number is None:
            continue
        vector = point.vector
        if not isinstance(vector, dict) or "dense" not in vector:
            raise RuntimeError(f"Ponto {point.id!r} não possui vetor dense.")
        batches[number].append(
            PointStruct(id=point.id, vector={"dense": vector["dense"]}, payload=point.payload)
        )
        if len(batches[number]) == BATCH_SIZE:
            client.upsert(
                collection_name=GROUP_COLLECTIONS[number],
                points=batches[number],
                wait=True,
            )
            batches[number].clear()
    for number, points in batches.items():
        if points:
            client.upsert(
                collection_name=GROUP_COLLECTIONS[number],
                points=points,
                wait=True,
            )
    for number, collection in GROUP_COLLECTIONS.items():
        actual = client.count(collection_name=collection, exact=True).count
        if actual != counts[number]:
            raise RuntimeError(f"{collection}: copiados {actual}, esperados {counts[number]}.")


def source_metadata(client: QdrantClient) -> dict[str, Any]:
    points = client.retrieve(
        collection_name=SOURCE_COLLECTION,
        ids=[0],
        with_payload=True,
        with_vectors=False,
    )
    if not points or not isinstance(points[0].payload, dict):
        raise RuntimeError(f"A collection original {SOURCE_COLLECTION!r} não tem metadata no ponto 0.")
    payload = points[0].payload
    if not payload.get("embedding_model"):
        raise RuntimeError("Metadata original não informa embedding_model.")
    return payload


def ensure_group_metadata(
    client: QdrantClient,
    counts: Counter[int],
    metadata: dict[str, Any],
    *,
    execute: bool,
) -> None:
    vector_config = dense_vector_config(client)
    missing: list[tuple[int, str]] = []
    for number, collection in GROUP_COLLECTIONS.items():
        if not client.collection_exists(collection):
            raise RuntimeError(f"A collection {collection!r} não existe.")
        points = client.retrieve(
            collection_name=collection,
            ids=[0],
            with_payload=True,
            with_vectors=False,
        )
        if points:
            payload = points[0].payload or {}
            if (
                payload.get("name") != collection
                or payload.get("embedding_model") != metadata["embedding_model"]
            ):
                raise RuntimeError(
                    f"O ponto 0 de {collection!r} existe, mas sua metadata não corresponde; "
                    "nenhum dado foi alterado."
                )
            continue
        missing.append((number, collection))

    if not execute:
        print(f"Dry-run: seriam adicionados pontos de metadata em {len(missing)} collections.")
        return

    for number, collection in missing:
        payload = {
            **metadata,
            "name": collection,
            "description": GROUP_LABELS[number],
            "document_count": counts[number],
            "source_collection": SOURCE_COLLECTION,
            "study_group": number,
        }
        client.upsert(
            collection_name=collection,
            points=[
                PointStruct(
                    id=0,
                    vector={"dense": [0.0] * vector_config.size},
                    payload=payload,
                )
            ],
            wait=True,
        )
        print(f"Metadata adicionada: {collection} ({counts[number]} chunks).")


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument(
        "--execute",
        action="store_true",
        help="Executa a operação explicitamente solicitada após validar os dados.",
    )
    parser.add_argument(
        "--repair-metadata",
        action="store_true",
        help="Adiciona metadata ausente às collections temáticas já existentes.",
    )
    parser.add_argument(
        "--expected-counts",
        type=Path,
        help="JSON com as contagens conferidas, obrigatório com --execute.",
    )
    args = parser.parse_args()

    client = build_client()
    counts, none_count, invalid_count = count_points(client)
    if args.repair_metadata:
        ensure_group_metadata(
            client,
            counts,
            source_metadata(client),
            execute=args.execute,
        )
        return 0

    print(f"Collection original: {SOURCE_COLLECTION}")
    for number, collection in GROUP_COLLECTIONS.items():
        print(
            f"study_group={number}: {counts[number]} pontos "
            f"(collection={collection})"
        )
    print(f"study_group=None: {none_count} pontos (não serão copiados)")
    if invalid_count:
        print(f"study_group inválido: {invalid_count} pontos (não serão copiados)")

    if not args.execute:
        print("Dry-run: nenhuma collection foi criada ou alterada.")
        return 0
    if args.expected_counts is None:
        raise SystemExit("--expected-counts é obrigatório com --execute.")
    expected = load_expected_counts(args.expected_counts)
    if invalid_count:
        raise SystemExit(
            "Há study_group inválido; nenhuma collection será criada até corrigir os dados."
        )
    if any(counts[number] != expected[number] for number in GROUP_COLLECTIONS):
        raise SystemExit("As contagens atuais não batem com --expected-counts.")

    vector_config = dense_vector_config(client)
    for collection in GROUP_COLLECTIONS.values():
        if client.collection_exists(collection):
            raise RuntimeError(
                f"A collection {collection!r} já existe; nada será apagado ou alterado."
            )
    for collection in GROUP_COLLECTIONS.values():
        client.create_collection(collection_name=collection, vectors_config={"dense": vector_config})
    copy_points(client, counts)
    ensure_group_metadata(
        client,
        counts,
        source_metadata(client),
        execute=True,
    )

    for number, collection in GROUP_COLLECTIONS.items():
        print(
            f"collection criada={collection}, study_group={number}, "
            f"quantidade={counts[number]}, esperada={expected[number]}"
        )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
