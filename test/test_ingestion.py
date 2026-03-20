from src.ingestion import ingest_sources

def test_empty_input():
    result = ingest_sources(urls=[])
    assert result == []


def test_invalid_url():
    urls = ["https://invalid-url-test-123.com"]
    result = ingest_sources(urls=urls)
    assert isinstance(result, list)
