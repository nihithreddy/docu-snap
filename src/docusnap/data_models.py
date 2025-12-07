"""
Data Models for Workshop Image Processor

This module defines the data structures used throughout the processing pipeline.
"""

from dataclasses import dataclass
from datetime import datetime
from pathlib import Path
from typing import List, Optional


@dataclass
class ImageResult:
    """
    Represents the processing results for a single image.
    
    Attributes:
        image_path: Path to the source image file
        success: Whether processing completed successfully
        error_message: Error details if processing failed
        extracted_text: Raw text extracted via OCR
        urls: List of URLs found in the image
        references: List of references/citations found
        dois: List of DOI identifiers found
        processing_time: Time taken to process this image (seconds)
    """
    image_path: Path
    success: bool
    error_message: Optional[str]
    extracted_text: Optional[str]
    urls: List[str]
    references: List[str]
    dois: List[str]
    processing_time: float


@dataclass
class ProcessingResults:
    """
    Represents the overall processing results for all images.
    
    Attributes:
        folder_path: Path to the folder containing images
        total_images: Total number of images discovered
        successful_images: Number of images processed successfully
        failed_images: Number of images that failed processing
        image_results: List of individual image results
        total_urls: Total count of URLs found across all images
        total_references: Total count of references found across all images
        total_dois: Total count of DOIs found across all images
        total_processing_time: Total time for all processing (seconds)
        timestamp: When processing was completed
    """
    folder_path: Path
    total_images: int
    successful_images: int
    failed_images: int
    image_results: List[ImageResult]
    total_urls: int
    total_references: int
    total_dois: int
    total_processing_time: float
    timestamp: datetime
