import pytest
from pydantic import TypeAdapter, ValidationError

from tasterr.catalog.normalize import to_summary
from tasterr.clients.tmdb import TmdbMediaResult
from tasterr.runtime_settings import LanguageCode


def test_native_catalog_language() -> None:
    adapter = TypeAdapter[str](LanguageCode)
    assert adapter.validate_python("de-DE") == "de-DE"
    with pytest.raises(ValidationError):
        adapter.validate_python("invalid")


def test_adult_flag_survives_summary() -> None:
    summary = to_summary(TmdbMediaResult(id=1, adult=True), "movie")
    assert summary is not None and summary.adult
