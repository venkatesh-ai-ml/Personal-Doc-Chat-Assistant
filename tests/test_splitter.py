from core.splitter import split_text, split_documents


def test_split_text_returns_chunks():
    sample_text = "A" * 2000
    chunks = split_text(sample_text)

    assert isinstance(chunks, list)
    assert len(chunks) > 1


def test_chunk_size_limit():
    sample_text = "A" * 2000
    chunks = split_text(sample_text)

    for chunk in chunks:
        assert len(chunk) <= 800  # CHUNK_SIZE


def test_split_documents_structure():
    documents = [{"content": "Hello world " * 200, "source": "test.txt"}]
    chunks = split_documents(documents)

    assert isinstance(chunks, list)
    assert "content" in chunks[0]
    assert "source" in chunks[0]