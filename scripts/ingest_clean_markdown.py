"""Ingestão dos Markdown limpos usando as implementações originais do projeto."""

from __future__ import annotations

import argparse
import csv
import math
import sys
from pathlib import Path
from typing import Any

from langchain_core.documents import Document

PROJECT_ROOT = Path(__file__).resolve().parents[1]
if str(PROJECT_ROOT) not in sys.path:
    sys.path.insert(0, str(PROJECT_ROOT))

from src.config import get_config
from src.document_processor import DocumentProcessor
from src.vector_store import EmbeddingManager, QdrantVectorStore


DEFAULT_INPUT_DIR = PROJECT_ROOT / "outputs/cancer_esofago_corpus_v1/markdown_clean"
DEFAULT_MANIFEST = PROJECT_ROOT / "outputs/cancer_esofago_corpus_v1/manifest_corpus_v1.csv"
DEFAULT_REPORT = PROJECT_ROOT / "outputs/cancer_esofago_corpus_v1/ingestion_report.csv"
COLLECTION_NAME = "cancer_esofago_corpus_v1"


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--input-dir", type=Path, default=DEFAULT_INPUT_DIR)
    parser.add_argument("--manifest", type=Path, default=DEFAULT_MANIFEST)
    parser.add_argument("--report", type=Path, default=DEFAULT_REPORT)
    parser.add_argument(
        "--test-only",
        action="store_true",
        help="Gera e valida um único embedding sem conectar ao Qdrant.",
    )
    return parser.parse_args()


def load_pdf_names(manifest_path: Path) -> dict[str, str]:
    with manifest_path.open("r", encoding="utf-8-sig", newline="") as handle:
        rows = csv.DictReader(handle)
        return {Path(row["pdf_name"]).stem: row["pdf_name"] for row in rows}


def markdown_files(input_dir: Path) -> list[Path]:
    files = sorted(input_dir.glob("*.md"))
    if not files:
        raise FileNotFoundError(f"Nenhum Markdown encontrado em {input_dir}")
    return files


def prepare_first_chunk(
    processor: DocumentProcessor, files: list[Path], pdf_names: dict[str, str]
) -> tuple[Document, str]:
    first_file = files[0]
    text = processor.load_document(str(first_file))
    chunks = processor.split_document(text)
    if not chunks:
        raise ValueError(f"O primeiro Markdown não produziu chunks: {first_file.name}")
    pdf_name = pdf_names.get(first_file.stem, f"{first_file.stem}.pdf")
    first_chunk = chunks[0]
    first_chunk.metadata.update(
        {
            "source": pdf_name,
            "file_name": pdf_name,
            "source_pdf": pdf_name,
            "chunk_index": 0,
        }
    )
    return first_chunk, pdf_name


def validate_embedding(embedding: list[float], expected_dimension: int) -> None:
    if len(embedding) != expected_dimension:
        raise ValueError(
            f"Dimensão inesperada: recebido {len(embedding)}, esperado "
            f"{expected_dimension}"
        )
    if not all(math.isfinite(float(value)) for value in embedding):
        raise ValueError("O vetor contém valores não finitos")
    if not any(float(value) != 0.0 for value in embedding):
        raise ValueError("O vetor é nulo")


def run_embedding_test(
    processor: DocumentProcessor,
    files: list[Path],
    pdf_names: dict[str, str],
    model_name: str,
) -> dict[str, Any]:
    document, pdf_name = prepare_first_chunk(processor, files, pdf_names)
    manager = EmbeddingManager(model_name)
    embedding = manager.get_embedding(document.page_content)
    validate_embedding(embedding, manager.dimension)
    return {
        "model": model_name,
        "provider": manager.provider,
        "dimension": len(embedding),
        "expected_dimension": manager.dimension,
        "vector_nonzero": True,
        "finite_values": True,
        "source_pdf": pdf_name,
        "chunk_index": document.metadata["chunk_index"],
        "text_characters": len(document.page_content),
    }


def collection_exists(store: QdrantVectorStore, name: str) -> bool:
    collections = store.client.get_collections()
    return any(item.name == name for item in collections.collections)


def write_report(path: Path, rows: list[dict[str, Any]]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    fieldnames = [
        "pdf_name",
        "status",
        "total_chunks",
        "inserted_chunks",
        "failed_chunks",
        "errors",
    ]
    with path.open("w", encoding="utf-8", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(rows)


def ingest(
    processor: DocumentProcessor,
    files: list[Path],
    pdf_names: dict[str, str],
    model_name: str,
    report_path: Path,
) -> None:
    store = QdrantVectorStore()
    if collection_exists(store, COLLECTION_NAME):
        raise RuntimeError(
            f"A collection isolada '{COLLECTION_NAME}' já existe; "
            "nenhuma alteração foi feita."
        )

    store.create_collection(
        COLLECTION_NAME,
        model_name,
        description="Markdown limpos do corpus cancer_esofago_corpus_v1",
    )

    report_rows: list[dict[str, Any]] = []
    for file_path in files:
        pdf_name = pdf_names.get(file_path.stem, f"{file_path.stem}.pdf")
        try:
            text = processor.load_document(str(file_path))
            chunks = processor.split_document(text)
        except Exception as error:
            report_rows.append(
                {
                    "pdf_name": pdf_name,
                    "status": "failed",
                    "total_chunks": 0,
                    "inserted_chunks": 0,
                    "failed_chunks": 0,
                    "errors": f"{type(error).__name__}: {error}",
                }
            )
            continue

        inserted = 0
        failures: list[str] = []
        for chunk_index, chunk in enumerate(chunks):
            chunk.metadata.update(
                {
                    "source": pdf_name,
                    "file_name": pdf_name,
                    "source_pdf": pdf_name,
                    "chunk_index": chunk_index,
                    "total_chunks": len(chunks),
                }
            )
            try:
                # Uma chamada por chunk permite registrar a falha sem inserir
                # um vetor inválido nem perder os chunks anteriores.
                if store.insert_documents(COLLECTION_NAME, [chunk], model_name):
                    inserted += 1
                else:
                    failures.append(f"chunk {chunk_index}: inserção retornou falso")
            except Exception as error:
                failures.append(
                    f"chunk {chunk_index}: {type(error).__name__}: {error}"
                )

        report_rows.append(
            {
                "pdf_name": pdf_name,
                "status": "ok" if not failures else "partial",
                "total_chunks": len(chunks),
                "inserted_chunks": inserted,
                "failed_chunks": len(failures),
                "errors": " | ".join(failures),
            }
        )

    write_report(report_path, report_rows)
    print(f"Relatório: {report_path}")
    print(f"Documentos processados: {len(report_rows)}")
    print(f"Chunks inseridos: {sum(int(row['inserted_chunks']) for row in report_rows)}")
    print(f"Falhas: {sum(int(row['failed_chunks']) for row in report_rows)}")


def main() -> int:
    args = parse_args()
    config = get_config()
    model_name = config.DEFAULT_EMBEDDING_MODEL
    files = markdown_files(args.input_dir)
    pdf_names = load_pdf_names(args.manifest)
    processor = DocumentProcessor()

    print(f"Markdown encontrados: {len(files)}")
    print(f"Modelo configurado: {model_name}")
    result = run_embedding_test(processor, files, pdf_names, model_name)
    print("Teste inicial de embedding aprovado:")
    for key, value in result.items():
        print(f"  {key}: {value}")

    if args.test_only:
        return 0

    ingest(processor, files, pdf_names, model_name, args.report)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
