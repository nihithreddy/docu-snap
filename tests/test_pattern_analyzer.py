"""
Tests for Pattern Analyzer Module
"""

import pytest
import sys
from pathlib import Path

# Add src directory to path
sys.path.insert(0, str(Path(__file__).parent.parent / "src"))

from docusnap.pattern_analyzer import extract_urls, extract_dois, extract_references, _extract_isbns


def test_extract_urls_basic():
    """Test basic URL extraction."""
    text = "Visit https://example.com and http://test.org for more info."
    urls = extract_urls(text)
    assert len(urls) == 2
    assert "https://example.com" in urls
    assert "http://test.org" in urls


def test_extract_urls_with_www():
    """Test URL extraction with www prefix."""
    text = "Check out www.example.com for details."
    urls = extract_urls(text)
    assert len(urls) == 1
    assert "www.example.com" in urls


def test_extract_urls_with_ftp():
    """Test FTP URL extraction."""
    text = "Download from ftp://files.example.com/data.zip"
    urls = extract_urls(text)
    assert len(urls) == 1
    assert "ftp://files.example.com/data.zip" in urls


def test_extract_urls_empty_text():
    """Test URL extraction with empty text."""
    urls = extract_urls("")
    assert urls == []


def test_extract_urls_no_urls():
    """Test URL extraction when no URLs present."""
    text = "This is just plain text without any links."
    urls = extract_urls(text)
    assert urls == []


def test_extract_dois_basic():
    """Test basic DOI extraction."""
    text = "See DOI: 10.1234/example.2024 for reference."
    dois = extract_dois(text)
    assert len(dois) == 1
    assert "10.1234/example.2024" in dois


def test_extract_dois_multiple():
    """Test extraction of multiple DOIs."""
    text = "References: 10.1234/abc.2024 and 10.5678/def.2023"
    dois = extract_dois(text)
    assert len(dois) == 2


def test_extract_dois_empty_text():
    """Test DOI extraction with empty text."""
    dois = extract_dois("")
    assert dois == []


def test_extract_references_author_year():
    """Test extraction of author-year citations."""
    text = "According to Smith et al., 2024, the results show..."
    refs = extract_references(text)
    assert len(refs) > 0
    # Should find the author-year pattern
    assert any("Smith" in ref and "2024" in ref for ref in refs)


def test_extract_references_numbered():
    """Test extraction of numbered references."""
    text = "Previous studies [1] and [12] have shown..."
    refs = extract_references(text)
    assert "[1]" in refs
    assert "[12]" in refs


def test_extract_references_with_doi():
    """Test that DOIs are included in references."""
    text = "See 10.1234/example.2024 for details."
    refs = extract_references(text)
    # Should include DOI in references
    assert any("10.1234/example.2024" in ref for ref in refs)


def test_extract_references_empty_text():
    """Test reference extraction with empty text."""
    refs = extract_references("")
    assert refs == []


def test_extract_isbns_basic():
    """Test basic ISBN extraction."""
    text = "Book ISBN: 978-0-123456-78-9 is available."
    isbns = _extract_isbns(text)
    assert len(isbns) == 1
    assert "978-0-123456-78-9" in isbns[0]


def test_extract_isbns_isbn10():
    """Test ISBN-10 extraction."""
    text = "ISBN 0123456789 or ISBN-10: 012345678X"
    isbns = _extract_isbns(text)
    assert len(isbns) >= 1


def test_extract_isbns_empty_text():
    """Test ISBN extraction with empty text."""
    isbns = _extract_isbns("")
    assert isbns == []


def test_url_validation_invalid():
    """Test that invalid URLs are filtered out."""
    text = "Not a URL: http:// or https://"
    urls = extract_urls(text)
    # Should not extract incomplete URLs
    assert len(urls) == 0


def test_duplicate_urls_preserved():
    """Test that duplicate URLs are preserved."""
    text = "Visit https://example.com and also https://example.com again."
    urls = extract_urls(text)
    # Should preserve duplicates as per requirement 3.4
    assert len(urls) == 2
    assert urls[0] == urls[1]


if __name__ == "__main__":
    pytest.main([__file__, "-v"])
