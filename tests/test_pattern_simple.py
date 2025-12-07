"""
Simple tests for Pattern Analyzer Module (without pytest)
"""

import sys
from pathlib import Path

# Add src directory to path
sys.path.insert(0, str(Path(__file__).parent.parent / "src"))

from docusnap.pattern_analyzer import extract_urls, extract_dois, extract_references, _extract_isbns


def test_extract_urls():
    """Test URL extraction."""
    print("Testing URL extraction...")
    
    # Test basic URLs
    text = "Visit https://example.com and http://test.org for more info."
    urls = extract_urls(text)
    print(f"  Found URLs: {urls}")
    assert len(urls) == 2, f"Expected 2 URLs, got {len(urls)}"
    assert "https://example.com" in urls
    assert "http://test.org" in urls
    
    # Test www URLs
    text = "Check out www.example.com for details."
    urls = extract_urls(text)
    print(f"  Found www URLs: {urls}")
    assert len(urls) == 1
    
    # Test FTP URLs
    text = "Download from ftp://files.example.com/data.zip"
    urls = extract_urls(text)
    print(f"  Found FTP URLs: {urls}")
    assert len(urls) == 1
    
    # Test duplicate preservation
    text = "Visit https://example.com and also https://example.com again."
    urls = extract_urls(text)
    print(f"  Found duplicate URLs: {urls}")
    assert len(urls) == 2, "Duplicates should be preserved"
    
    print("  ✓ URL extraction tests passed")


def test_extract_dois():
    """Test DOI extraction."""
    print("\nTesting DOI extraction...")
    
    text = "See DOI: 10.1234/example.2024 for reference."
    dois = extract_dois(text)
    print(f"  Found DOIs: {dois}")
    assert len(dois) == 1
    assert "10.1234/example.2024" in dois
    
    # Test multiple DOIs
    text = "References: 10.1234/abc.2024 and 10.5678/def.2023"
    dois = extract_dois(text)
    print(f"  Found multiple DOIs: {dois}")
    assert len(dois) == 2
    
    print("  ✓ DOI extraction tests passed")


def test_extract_references():
    """Test reference extraction."""
    print("\nTesting reference extraction...")
    
    # Test author-year
    text = "According to Smith et al., 2024, the results show..."
    refs = extract_references(text)
    print(f"  Found author-year refs: {refs}")
    assert len(refs) > 0
    assert any("Smith" in ref and "2024" in ref for ref in refs)
    
    # Test numbered references
    text = "Previous studies [1] and [12] have shown..."
    refs = extract_references(text)
    print(f"  Found numbered refs: {refs}")
    assert "[1]" in refs
    assert "[12]" in refs
    
    print("  ✓ Reference extraction tests passed")


def test_extract_isbns():
    """Test ISBN extraction."""
    print("\nTesting ISBN extraction...")
    
    text = "Book ISBN: 978-0-123456-78-9 is available."
    isbns = _extract_isbns(text)
    print(f"  Found ISBNs: {isbns}")
    assert len(isbns) == 1
    assert "978-0-123456-78-9" in isbns[0]
    
    print("  ✓ ISBN extraction tests passed")


def test_empty_inputs():
    """Test with empty inputs."""
    print("\nTesting empty inputs...")
    
    assert extract_urls("") == []
    assert extract_dois("") == []
    assert extract_references("") == []
    assert _extract_isbns("") == []
    
    print("  ✓ Empty input tests passed")


if __name__ == "__main__":
    print("Running Pattern Analyzer Tests\n" + "="*50)
    
    try:
        test_extract_urls()
        test_extract_dois()
        test_extract_references()
        test_extract_isbns()
        test_empty_inputs()
        
        print("\n" + "="*50)
        print("✓ All tests passed!")
        
    except AssertionError as e:
        print(f"\n✗ Test failed: {e}")
        exit(1)
    except Exception as e:
        print(f"\n✗ Error: {e}")
        exit(1)
