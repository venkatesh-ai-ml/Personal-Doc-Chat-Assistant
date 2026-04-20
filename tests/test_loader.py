import os
import pytest
from core.loader import load_documents

TEST_FOLDER = "data/raw"


def test_load_documents_returns_list():
    docs = load_documents(TEST_FOLDER)
    assert isinstance(docs, list)


def test_documents_have_required_keys():
    docs = load_documents(TEST_FOLDER)

    if len(docs) > 0:
        doc = docs[0]
        assert "content" in doc
        assert "source" in doc


def test_loaded_content_not_empty():
    docs = load_documents(TEST_FOLDER)

    for doc in docs:
        assert len(doc["content"]) > 0