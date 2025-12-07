"""
Pattern Analyzer Module

Identifies URLs, references, citations, DOIs, and ISBNs in extracted text
using regular expression pattern matching.
"""

import re
import logging
from typing import List
from urllib.parse import urlparse


logger = logging.getLogger(__name__)


def extract_urls(text: str) -> List[str]:
    """
    Extracts URLs from text using pattern matching.
    
    Identifies URLs with common schemes (http, https, ftp, www) and validates
    that extracted URLs conform to valid URL syntax.
    
    Args:
        text: Text to analyze
        
    Returns:
        List of discovered URLs (may contain duplicates if URL appears multiple times)
    """
    if not text:
        return []
    
    try:
        # Comprehensive URL regex supporting http, https, ftp, www
        # Matches URLs with various schemes and formats
        url_pattern = r'(?:(?:https?|ftp):\/\/|www\.)[^\s/$.?#].[^\s]*'
        
        # Find all URL matches
        potential_urls = re.findall(url_pattern, text, re.IGNORECASE)
        
        # Validate and clean URLs
        valid_urls = []
        for url in potential_urls:
            # Clean up trailing punctuation that might be captured
            url = url.rstrip('.,;:!?)')
            
            # Validate URL syntax
            if _is_valid_url(url):
                valid_urls.append(url)
            else:
                logger.debug(f"Rejected invalid URL: {url}")
        
        return valid_urls
    
    except Exception as e:
        logger.error(f"Error extracting URLs: {type(e).__name__}: {str(e)}")
        return []


def _is_valid_url(url: str) -> bool:
    """
    Validates that a URL conforms to valid URL syntax.
    
    Args:
        url: URL string to validate
        
    Returns:
        True if URL is syntactically valid, False otherwise
    """
    try:
        # Add scheme if missing (for www. URLs)
        test_url = url
        if url.startswith('www.'):
            test_url = 'http://' + url
        
        result = urlparse(test_url)
        
        # Check that we have at least a scheme and netloc
        # and that the netloc contains at least one dot (domain.tld)
        return all([
            result.scheme in ['http', 'https', 'ftp'],
            result.netloc,
            '.' in result.netloc
        ])
    except Exception:
        return False


def extract_dois(text: str) -> List[str]:
    """
    Extracts DOI identifiers from text.
    
    DOIs follow the format: 10.xxxx/xxxxx where xxxx is at least 4 digits
    
    Args:
        text: Text to analyze
        
    Returns:
        List of discovered DOIs
    """
    if not text:
        return []
    
    try:
        # Standard DOI format: 10.xxxx/xxxxx
        # The prefix is always 10. followed by at least 4 digits
        # The suffix can contain various characters
        doi_pattern = r'10\.\d{4,}/[^\s]+'
        
        dois = re.findall(doi_pattern, text)
        
        # Clean up trailing punctuation
        dois = [doi.rstrip('.,;:!?)') for doi in dois]
        
        return dois
    
    except Exception as e:
        logger.error(f"Error extracting DOIs: {type(e).__name__}: {str(e)}")
        return []


def extract_references(text: str) -> List[str]:
    """
    Extracts references and citations from text.
    
    Recognizes common citation formats:
    - Author-year format: (Author et al., YYYY) or Author et al. (YYYY)
    - Numbered references: [1], [12], etc.
    - Bibliographic entries: Author names followed by year and title
    
    Args:
        text: Text to analyze
        
    Returns:
        List of discovered references
    """
    if not text:
        return []
    
    try:
        references = []
        
        # Pattern 1: Author-year citations
        # Matches: (Smith et al., 2024) or Smith et al. (2024)
        # Also matches: (Author, YYYY) or Author (YYYY)
        author_year_pattern = r'(?:[A-Z][a-z]+(?:\s+et\s+al\.?)?(?:\s*,\s*|\s+)\(?\d{4}\)?|\([A-Z][a-z]+(?:\s+et\s+al\.?)?\s*,\s*\d{4}\))'
        author_year_refs = re.findall(author_year_pattern, text)
        references.extend(author_year_refs)
        
        # Pattern 2: Numbered references
        # Matches: [1], [12], [123]
        numbered_pattern = r'\[\d{1,3}\]'
        numbered_refs = re.findall(numbered_pattern, text)
        references.extend(numbered_refs)
        
        # Pattern 3: Bibliographic entries
        # Matches lines that look like: Author, A. (YYYY). Title...
        # or Author, A., & Author, B. (YYYY). Title...
        biblio_pattern = r'[A-Z][a-z]+,\s+[A-Z]\.(?:\s*,?\s*&?\s*[A-Z][a-z]+,\s+[A-Z]\.)*\s*\(\d{4}\)\.?\s+[A-Z][^.!?]*[.!?]'
        biblio_refs = re.findall(biblio_pattern, text)
        references.extend(biblio_refs)
        
        # Pattern 4: DOI-based references (already extracted separately but may appear in reference context)
        # We include them here for completeness in reference lists
        doi_refs = extract_dois(text)
        references.extend([f"DOI: {doi}" for doi in doi_refs])
        
        # Pattern 5: ISBN-based references
        isbn_refs = _extract_isbns(text)
        references.extend([f"ISBN: {isbn}" for isbn in isbn_refs])
        
        return references
    
    except Exception as e:
        logger.error(f"Error extracting references: {type(e).__name__}: {str(e)}")
        return []


def _extract_isbns(text: str) -> List[str]:
    """
    Helper function to extract ISBN numbers from text.
    
    Recognizes both ISBN-10 and ISBN-13 formats with various separators.
    
    Args:
        text: Text to analyze
        
    Returns:
        List of discovered ISBN numbers
    """
    if not text:
        return []
    
    try:
        # ISBN-10 and ISBN-13 formats
        # Matches: ISBN 978-0-123456-78-9, ISBN-13: 978-0-123456-78-9, ISBN 0123456789, etc.
        # More flexible pattern to capture the full ISBN string
        isbn_pattern = r'ISBN[-:\s]*(?:97[89][-\s]*)?(?:\d[-\s]*){9,12}[\dX]'
        
        isbns = re.findall(isbn_pattern, text, re.IGNORECASE)
        
        # Clean up the matches
        isbns = [isbn.strip() for isbn in isbns]
        
        return isbns
    
    except Exception as e:
        logger.error(f"Error extracting ISBNs: {type(e).__name__}: {str(e)}")
        return []
