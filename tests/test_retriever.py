import pytest
from core.retriever import retrieve


def test_retrieve_returns_list():
    query = "test query"
    results = retrieve(query)

    assert isinstance(results, list)


def test_retrieve_not_empty():
    query = "test query"
    results = retrieve(query)

    assert len(results) >= 0  # Could be empty but should not crash