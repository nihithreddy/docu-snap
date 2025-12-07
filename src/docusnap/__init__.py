"""
DocuSnap

A Python tool for extracting URLs, references, and citations from presentation photographs.
Document information from snapshots - quickly and accurately.
"""

__version__ = "1.0.0"
__author__ = "DocuSnap Team"

from .data_models import ImageResult, ProcessingResults
from .image_discovery import validate_folder, discover_images
from .ocr_processor import extract_text_from_image
from .pattern_analyzer import extract_urls, extract_references, extract_dois
from .markdown_generator import generate_markdown

__all__ = [
    "ImageResult",
    "ProcessingResults",
    "validate_folder",
    "discover_images",
    "extract_text_from_image",
    "extract_urls",
    "extract_references",
    "extract_dois",
    "generate_markdown",
]
