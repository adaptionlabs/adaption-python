from __future__ import annotations

from typing import get_args, get_type_hints

import pytest

from adaption.lib.upload import SUPPORTED_FORMATS, FileFormat, ProcessingMode, build_file_source
from adaption.types.dataset_create_params import Source, SourceColumnMapping


def test_omits_unset_optional_keys() -> None:
    source = build_file_source("csv", "my-dataset", None, None)
    assert source == {"file_format": "csv", "name": "my-dataset"}


def test_forwards_raw_mode_and_mapping() -> None:
    mapping = SourceColumnMapping(prompt="question", completion="answer")
    source = build_file_source("jsonl", "qa", "raw", mapping)
    assert source.get("processing_mode") == "raw"
    assert source.get("column_mapping") == mapping


def test_raw_without_mapping_is_rejected() -> None:
    with pytest.raises(ValueError, match="column_mapping is required"):
        build_file_source("csv", "qa", "raw", None)


def test_adapt_mode_does_not_require_mapping() -> None:
    source = build_file_source("csv", "qa", "adapt", None)
    assert source.get("processing_mode") == "adapt"
    assert "column_mapping" not in source


@pytest.mark.parametrize("file_format", ["pdf", "docx", "pptx", "xlsx", "html", "zip", "txt"])
def test_raw_rejects_non_tabular_format(file_format: FileFormat) -> None:
    mapping = SourceColumnMapping(prompt="question", completion="answer")
    with pytest.raises(ValueError, match="needs a tabular file"):
        build_file_source(file_format, "qa", "raw", mapping)


@pytest.mark.parametrize("processing_mode", ["adapt", None])
def test_non_raw_accepts_non_tabular_format(processing_mode: ProcessingMode | None) -> None:
    source = build_file_source("pdf", "report", processing_mode, None)
    assert source.get("file_format") == "pdf"


def test_supported_formats_match_api_enum() -> None:
    api_formats = set(get_args(get_type_hints(Source)["file_format"]))
    assert set(SUPPORTED_FORMATS.values()) == api_formats
