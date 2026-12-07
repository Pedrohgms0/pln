"""Prepara Markdown limpo de PDFs científicos sem chamar LLMs ou Qdrant."""

from __future__ import annotations

import argparse
import csv
import re
import sys
import unicodedata
from collections import Counter
from pathlib import Path
from typing import Iterable

try:
    import pymupdf4llm
except ImportError:  # pragma: no cover - exercised by the CLI error path
    pymupdf4llm = None

try:
    import fitz
except ImportError:  # pragma: no cover - provided by PyMuPDF4LLM
    fitz = None

REFERENCE_RE = re.compile(
    r"^(?:REFERENCIAS?|REFERENCES?|BIBLIOGRAFIA|BIBLIOGRAPHY)"
    r"(?:\s+BIBLIOGRAFICAS?)?$",
    re.IGNORECASE,
)
PAGE_NUMBER_RE = re.compile(r"^\s*(?:p(?:ágina|agina)?\.?\s*)?\d{1,4}\s*$", re.IGNORECASE)
PAGE_END_MARKER_RE = re.compile(r"^\s*---\s*end\s+of\s+page\s*=\s*\d+\s*---\s*$", re.IGNORECASE)
PAGE_HEADING_RE = re.compile(r"^\s*#{1,6}\s+página\s+\d+\s*$", re.IGNORECASE)
BRACKET_CITATION_RE = re.compile(
    r"(?<!\w)\[(?:\d{1,3}(?:\s*[-,;]\s*\d{1,3})*|"
    r"\d{1,3}\s*[-–]\s*\d{1,3})\](?!\w)"
)
PAREN_RE = re.compile(r"\(([^()\n]{1,180})\)")
YEAR_RE = re.compile(r"\b(?:19|20)\d{2}[a-z]?\b", re.IGNORECASE)
AUTHOR_RE = re.compile(r"[A-ZÁÀÃÂÉÊÍÓÔÕÚÇ][A-Za-zÀ-ÿ'’-]{2,}")


def is_bibliographic_heading(line: str) -> bool:
    """Recognize an isolated bibliography heading, including Markdown styling."""
    plain = re.sub(r"^\s*#{1,6}\s*", "", line).strip()
    plain = re.sub(r"^[*_`~]+|[*_`~]+$", "", plain).strip()
    if re.search(r"\.{3,}", plain):
        return False
    plain = re.sub(r"^\d+(?:[.)]|\s)+", "", plain).strip()
    plain = re.sub(r"^[*_`~]+|[*_`~]+$", "", plain).strip(" :")
    comparable = "".join(
        char
        for char in unicodedata.normalize("NFD", plain)
        if unicodedata.category(char) != "Mn"
    )
    return bool(REFERENCE_RE.fullmatch(comparable))


def normalize_text(text: str) -> str:
    text = unicodedata.normalize("NFKC", text.replace("\r\n", "\n").replace("\r", "\n"))
    text = text.replace("\u00a0", " ")
    lines = [re.sub(r"[ \t]+", " ", line).strip() for line in text.split("\n")]
    output: list[str] = []
    blank = False
    for line in lines:
        if not line:
            if not blank:
                output.append("")
            blank = True
        else:
            output.append(line)
            blank = False
    return "\n".join(output).strip()


def repeated_page_lines(pages: list[str]) -> set[str]:
    counts: Counter[str] = Counter()
    for page in pages:
        lines = [line.strip() for line in normalize_text(page).splitlines() if line.strip()]
        counts.update(set(lines[:4] + lines[-4:]))
    return {
        line for line, count in counts.items()
        if count >= 2 and 4 <= len(line) <= 160 and not PAGE_NUMBER_RE.fullmatch(line)
    }


def _is_author_year_citation(content: str) -> bool:
    if not YEAR_RE.search(content) or "%" in content:
        return False
    if re.search(r"\b(?:p|pp|n|cm|mm|mg|ml|kg|IC|OR|RR|HR)\s*=", content, re.I):
        return False
    authors = AUTHOR_RE.findall(content)
    return bool(authors and (
        re.search(r"\bet\s+al\.?", content, re.I)
        or ";" in content
        or re.search(r",\s*(?:19|20)\d{2}", content)
    ))


def remove_citations(text: str) -> tuple[str, int]:
    removed = 0

    def bracket(match: re.Match[str]) -> str:
        nonlocal removed
        removed += 1
        return ""

    text = BRACKET_CITATION_RE.sub(bracket, text)

    def parenthetical(match: re.Match[str]) -> str:
        nonlocal removed
        if _is_author_year_citation(match.group(1)):
            removed += 1
            return ""
        return match.group(0)

    return PAREN_RE.sub(parenthetical, text), removed


def reorder_two_column_words(
    words: list[tuple], page_width: float, column_boundary: float | None = None
) -> str:
    """Read a two-column page from top to bottom in the left column first."""
    columns: list[list[tuple]] = [[], []]
    midpoint = column_boundary if column_boundary is not None else page_width / 2
    for word in words:
        columns[0 if word[0] < midpoint else 1].append(word)

    lines: list[str] = []
    for column in columns:
        grouped: list[list[tuple]] = []
        for word in sorted(column, key=lambda item: (item[1], item[0])):
            if not grouped or abs(word[1] - grouped[-1][0][1]) > 2:
                grouped.append([word])
            else:
                grouped[-1].append(word)
        lines.extend(" ".join(word[4] for word in line) for line in grouped)
    return "\n".join(lines)


def extract_0002_page_three(pdf_path: Path) -> str:
    if fitz is None:
        raise RuntimeError("PyMuPDF não está disponível para corrigir a ordem em colunas do PDF 0002.")
    with fitz.open(pdf_path) as document:
        if len(document) < 3:
            raise RuntimeError("PDF 0002 não contém a página esperada com duas colunas.")
        page = document[2]
        return reorder_two_column_words(
            page.get_text("words", sort=False),
            page.rect.width,
            column_boundary=page.rect.width * 0.61,
        )


def clean_pages(pages: list[str]) -> dict[str, object]:
    repeated = repeated_page_lines(pages)
    lines: list[str] = []
    repeated_removed = 0
    for number, page in enumerate(pages, 1):
        lines.append(f"## Página {number}")
        for line in normalize_text(page).splitlines():
            if line in repeated or PAGE_NUMBER_RE.fullmatch(line):
                repeated_removed += 1
                continue
            lines.append(line)

    reference_candidates = [
        index for index, line in enumerate(lines)
        if is_bibliographic_heading(line) and index >= max(3, len(lines) // 3)
    ]
    reference_index = reference_candidates[-1] if reference_candidates else None
    references_detected = reference_index is not None
    warnings: list[str] = []
    if references_detected:
        lines = lines[:reference_index]
        while lines and (
            not lines[-1].strip()
            or PAGE_END_MARKER_RE.fullmatch(lines[-1])
            or PAGE_HEADING_RE.fullmatch(lines[-1])
            or PAGE_NUMBER_RE.fullmatch(lines[-1])
        ):
            lines.pop()
        warnings.append("Seção bibliográfica removida; revisar o ponto de corte.")
    elif any(is_bibliographic_heading(line) for line in lines):
        warnings.append("Título de referências em posição ambígua; conteúdo preservado.")
    cleaned, citations_removed = remove_citations("\n".join(lines))
    if repeated_removed:
        warnings.append(f"{repeated_removed} linhas repetitivas ou paginação removidas.")
    if citations_removed:
        warnings.append(f"{citations_removed} citações bibliográficas removidas.")
    return {
        "text": normalize_text(cleaned) + "\n",
        "references_detected": references_detected,
        "citations_removed": citations_removed,
        "repeated_lines_removed": repeated_removed,
        "warnings": " ".join(warnings),
    }


def extract_pages(pdf_path: Path) -> list[str]:
    if pymupdf4llm is None:
        raise RuntimeError("PyMuPDF4LLM não está instalado.")
    chunks = pymupdf4llm.to_markdown(
        str(pdf_path), page_chunks=True, page_separators=True,
        ignore_images=True, table_strategy="lines_strict",
    )
    pages = [chunk["text"] for chunk in chunks if isinstance(chunk, dict) and isinstance(chunk.get("text"), str)]
    if len(pages) != len(chunks):
        raise RuntimeError("PyMuPDF4LLM retornou uma página sem texto válido.")
    if pdf_path.name.startswith("0002_"):
        pages[2] = extract_0002_page_three(pdf_path)
    return pages


def extract_markdown(pdf_path: Path) -> str:
    pages = extract_pages(pdf_path)
    return "\n".join(
        f"## Página {index}\n\n{page.rstrip()}"
        for index, page in enumerate(pages, 1)
    )


def unique_path(directory: Path, filename: str) -> Path:
    directory.mkdir(parents=True, exist_ok=True)
    candidate = directory / filename
    index = 2
    while candidate.exists():
        candidate = directory / f"{Path(filename).stem}_{index}{Path(filename).suffix}"
        index += 1
    return candidate


def process_pdf(pdf_path: Path, output_dir: Path) -> dict[str, object]:
    pages = extract_pages(pdf_path)
    original = "\n".join(
        f"## Página {index}\n\n{page.rstrip()}"
        for index, page in enumerate(pages, 1)
    )
    result = clean_pages(pages)
    original_path = unique_path(output_dir / "markdown_original", f"{pdf_path.stem}.md")
    clean_path = unique_path(output_dir / "markdown_clean", f"{pdf_path.stem}.md")
    original_path.write_text(f"# {pdf_path.stem}\n\n{normalize_text(original)}\n", encoding="utf-8")
    clean_path.write_text(f"# {pdf_path.stem}\n\n{result['text']}", encoding="utf-8")
    row = {
        "pdf_name": pdf_path.name,
        "characters_before": len(original),
        "characters_after": len(str(result["text"])),
        "references_detected": result["references_detected"],
        "citations_removed": result["citations_removed"],
        "repeated_lines_removed": result["repeated_lines_removed"],
        "warnings": result["warnings"],
        "status": "ok",
    }
    report_path = unique_path(output_dir / "reports", f"{pdf_path.stem}.csv")
    with report_path.open("w", encoding="utf-8", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=list(row))
        writer.writeheader()
        writer.writerow(row)
    return row


def process_corpus(input_dir: Path, output_dir: Path) -> list[dict[str, object]]:
    rows = []
    pdf_paths = sorted(input_dir.glob("*.pdf"), key=lambda path: path.name.casefold())
    for path in pdf_paths:
        try:
            rows.append(process_pdf(path, output_dir))
        except Exception as exc:
            rows.append({"pdf_name": path.name, "status": "error", "warnings": f"{type(exc).__name__}: {exc}"})
    return rows


def main(argv: Iterable[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--input-dir", type=Path, default=Path("pdfs"))
    parser.add_argument("--output-dir", type=Path, default=Path("outputs/cancer_esofago_preparation"))
    args = parser.parse_args(argv)
    try:
        rows = process_corpus(args.input_dir, args.output_dir)
    except RuntimeError as exc:
        print(str(exc), file=sys.stderr)
        return 1
    for row in rows:
        print(f"{row['pdf_name']}: {row['status']}")
    return 0 if all(row["status"] == "ok" for row in rows) else 1


if __name__ == "__main__":
    raise SystemExit(main())
