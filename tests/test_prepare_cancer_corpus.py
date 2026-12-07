import pytest

from scripts.prepare_cancer_corpus import (
    clean_pages,
    normalize_text,
    process_corpus,
    remove_citations,
    reorder_two_column_words,
)


def test_normalization_preserves_accents_and_paragraphs():
    assert normalize_text("  Câncer   de esôfago\r\n\r\n  Estadiamento  ") == (
        "Câncer de esôfago\n\nEstadiamento"
    )


def test_citations_are_removed_but_scientific_values_are_preserved():
    text = (
        "Taxa de 95% (IC 95%, 1,2-3,4), n = 30, p = 0,04. "
        "(Silva et al., 2020) [1-3]. Dose de 50 mg em 2024."
    )
    cleaned, count = remove_citations(text)
    assert "95%" in cleaned and "IC 95%" in cleaned
    assert "n = 30" in cleaned and "p = 0,04" in cleaned
    assert "50 mg" in cleaned and "2024" in cleaned
    assert "Silva et al." not in cleaned and "[1-3]" not in cleaned
    assert count == 2


def test_clean_pages_removes_references_and_repeated_headers():
    result = clean_pages([
        "Cabeçalho\nResultado: 42 pacientes, 60%.\n",
        "Cabeçalho\nConclusão: sobrevida de 24 meses.\nREFERÊNCIAS\n[1] Autor. 2020.",
    ])
    assert result["references_detected"] is True
    assert "42 pacientes" in result["text"]
    assert "60%" in result["text"]
    assert "24 meses" in result["text"]
    assert "Autor" not in result["text"]
    assert result["repeated_lines_removed"] >= 1


@pytest.mark.parametrize(
    "heading",
    [
        "**REFERÊNCIAS**",
        "Referências Bibliográficas",
        "## **REFERÊNCIAS BIBLIOGRÁFICAS**",
        "REFERENCIAS",
        "# REFERENCES",
        "__BIBLIOGRAFIA__",
        "BIBLIOGRAPHY",
        "**8 REFERÊNCIAS**",
    ],
)
def test_clean_pages_removes_markdown_bibliography_heading_and_following_pages(heading):
    result = clean_pages([
        "Método: 42 pacientes, 60%.\nConclusão: sobrevida de 24 meses.",
        f"{heading}\n[1] Autor, 2020.\n3",
    ])
    assert result["references_detected"] is True
    assert "42 pacientes" in result["text"]
    assert "60%" in result["text"]
    assert "sobrevida de 24 meses" in result["text"]
    assert heading not in result["text"]
    assert "Autor" not in result["text"]
    assert "\n3\n" not in result["text"]


def test_clean_pages_removes_exact_formatted_references_heading():
    result = clean_pages([
        "Resultado clínico: 42 pacientes, 60%.\nSobrevida de 24 meses.",
        "**REFERÊNCIAS**\n[1] Autor. Revista. 2020.\n## Página 12\n13",
    ])
    assert result["references_detected"] is True
    assert "Resultado clínico: 42 pacientes, 60%." in result["text"]
    assert "Sobrevida de 24 meses." in result["text"]
    assert "REFERÊNCIAS" not in result["text"]
    assert "Autor. Revista" not in result["text"]
    assert "Página 12" not in result["text"]


def test_clean_pages_removes_trailing_page_markers_after_reference_cut():
    result = clean_pages([
        "Resultado clínico: 42 pacientes, 60%.\n"
        "--- end of page=7 ---\n## Página 9",
        "**REFERÊNCIAS**\n[1] Autor. Revista. 2020.",
    ])
    assert result["references_detected"] is True
    assert "42 pacientes, 60%" in result["text"]
    assert "end of page" not in result["text"]
    assert "## Página 9" not in result["text"]


def test_clean_pages_uses_real_heading_after_dotted_table_of_contents_entry():
    result = clean_pages([
        "**8 REFERÊNCIAS....................................................................43**",
        "Introdução: referências anteriores foram analisadas.",
        "Resultado: 42 pacientes, 60%.",
        "**8 REFERÊNCIAS**\n[1] Dez, (2012). Revista científica.",
    ])
    assert result["references_detected"] is True
    assert "referências anteriores foram analisadas" in result["text"]
    assert "42 pacientes, 60%" in result["text"]
    assert "Dez" not in result["text"]


def test_clean_pages_removes_bibliography_before_cleaning_its_citations():
    result = clean_pages([
        "Conclusão: o tratamento foi eficaz.",
        "## **REFERÊNCIAS BIBLIOGRÁFICAS**\n(Dez, 2012)\n[1] Autor.",
    ])
    assert result["references_detected"] is True
    assert result["citations_removed"] == 0
    assert "Conclusão: o tratamento foi eficaz." in result["text"]


def test_reorder_two_column_words_reads_left_column_before_right_column():
    words = [
        (310, 20, 350, 30, "direita", 0, 0, 0),
        (20, 20, 60, 30, "esquerda", 0, 0, 0),
        (20, 40, 60, 50, "corpo", 0, 1, 0),
        (310, 40, 350, 50, "referência", 0, 1, 0),
    ]
    assert reorder_two_column_words(words, 600) == (
        "esquerda\ncorpo\n"
        "direita\nreferência"
    )


def test_process_corpus_considers_all_pdfs_in_input_directory(tmp_path, monkeypatch):
    pdfs = [tmp_path / f"{index:02d}.pdf" for index in range(1, 13)]
    for path in pdfs:
        path.touch()
    processed = []

    def fake_process_pdf(path, _output_dir):
        processed.append(path.name)
        return {"pdf_name": path.name, "status": "ok"}

    monkeypatch.setattr("scripts.prepare_cancer_corpus.process_pdf", fake_process_pdf)
    rows = process_corpus(tmp_path, tmp_path / "output")

    assert len(rows) == 12
    assert processed == [path.name for path in sorted(pdfs, key=lambda path: path.name.casefold())]
