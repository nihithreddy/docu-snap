"""
OCR Processor Module

Extracts text from images using Tesseract OCR with preprocessing
to improve accuracy and robust error handling.
"""

import logging
from pathlib import Path
from typing import Optional
from PIL import Image, ImageFilter, ImageEnhance
import pytesseract
from functools import wraps
import threading
import sys
import os


logger = logging.getLogger(__name__)


# Configure Tesseract path for Windows if not in PATH
if os.name == 'nt':  # Windows
    tesseract_path = r'C:\Program Files\Tesseract-OCR\tesseract.exe'
    if os.path.exists(tesseract_path):
        pytesseract.pytesseract.tesseract_cmd = tesseract_path
        logger.debug(f"Tesseract path configured: {tesseract_path}")
    else:
        logger.warning("Tesseract not found at default Windows location")


class TimeoutError(Exception):
    """Raised when OCR processing exceeds timeout limit."""
    pass


def with_timeout(seconds):
    """
    Decorator to add timeout to function execution.
    Works cross-platform (Windows, Linux, macOS).
    
    Args:
        seconds: Maximum execution time in seconds
    """
    def decorator(func):
        @wraps(func)
        def wrapper(*args, **kwargs):
            result = [None]
            exception = [None]
            
            def target():
                try:
                    result[0] = func(*args, **kwargs)
                except Exception as e:
                    exception[0] = e
            
            thread = threading.Thread(target=target)
            thread.daemon = True
            thread.start()
            thread.join(timeout=seconds)
            
            if thread.is_alive():
                # Thread is still running, timeout occurred
                raise TimeoutError(f"Function execution exceeded {seconds} seconds")
            
            if exception[0]:
                raise exception[0]
            
            return result[0]
        return wrapper
    return decorator


def preprocess_image(image: Image.Image) -> Image.Image:
    """
    Preprocesses image to improve OCR accuracy.
    
    Applies grayscale conversion, thresholding, and denoising
    to enhance text visibility and reduce OCR errors.
    
    Args:
        image: PIL Image object to preprocess
        
    Returns:
        Preprocessed PIL Image object
    """
    # Convert to grayscale
    if image.mode != 'L':
        image = image.convert('L')
    
    # Enhance contrast to make text more visible
    enhancer = ImageEnhance.Contrast(image)
    image = enhancer.enhance(2.0)
    
    # Apply denoising using median filter
    image = image.filter(ImageFilter.MedianFilter(size=3))
    
    # Apply adaptive thresholding by converting to binary
    # This helps separate text from background
    threshold = 128
    image = image.point(lambda p: 255 if p > threshold else 0)
    
    # Resize if image is too small (improves OCR accuracy)
    width, height = image.size
    if width < 1000 or height < 1000:
        scale_factor = max(1000 / width, 1000 / height)
        new_width = int(width * scale_factor)
        new_height = int(height * scale_factor)
        image = image.resize((new_width, new_height), Image.Resampling.LANCZOS)
    
    # Resize if image is too large (improves performance)
    max_dimension = 4000
    if width > max_dimension or height > max_dimension:
        scale_factor = min(max_dimension / width, max_dimension / height)
        new_width = int(width * scale_factor)
        new_height = int(height * scale_factor)
        image = image.resize((new_width, new_height), Image.Resampling.LANCZOS)
    
    return image


@with_timeout(30)
def _extract_text_with_timeout(image: Image.Image) -> str:
    """
    Internal function to extract text with timeout protection.
    
    Args:
        image: Preprocessed PIL Image object
        
    Returns:
        Extracted text string
    """
    # Configure Tesseract with optimal settings
    # PSM 3: Fully automatic page segmentation (default)
    # OEM 1: LSTM neural net mode
    custom_config = r'--oem 1 --psm 3'
    
    text = pytesseract.image_to_string(image, config=custom_config, lang='eng')
    return text


def extract_text_from_image(image_path: Path) -> Optional[str]:
    """
    Extracts text from an image using OCR with preprocessing and error handling.
    
    The function:
    1. Loads the image from the specified path
    2. Preprocesses it to improve OCR accuracy
    3. Applies Tesseract OCR with optimal configuration
    4. Handles errors gracefully (corrupted images, OCR failures, timeouts)
    
    Args:
        image_path: Path to the image file
        
    Returns:
        Extracted text string, or None if extraction fails
    """
    try:
        # Load the image
        logger.debug(f"Loading image: {image_path}")
        image = Image.open(image_path)
        
        # Verify image is valid
        image.verify()
        # Reopen after verify (verify closes the file)
        image = Image.open(image_path)
        
        # Preprocess the image
        logger.debug(f"Preprocessing image: {image_path}")
        preprocessed_image = preprocess_image(image)
        
        # Extract text with timeout protection
        logger.debug(f"Extracting text from: {image_path}")
        text = _extract_text_with_timeout(preprocessed_image)
        
        # Clean up whitespace
        text = text.strip()
        
        if not text:
            logger.warning(f"No text extracted from: {image_path}")
            return None
        
        logger.debug(f"Successfully extracted {len(text)} characters from: {image_path}")
        return text
        
    except TimeoutError:
        logger.error(f"OCR processing timed out (30s limit) for: {image_path}")
        return None
    
    except PermissionError as e:
        logger.error(f"Permission denied reading image: {image_path}")
        return None
    
    except FileNotFoundError as e:
        logger.error(f"Image file not found: {image_path}")
        return None
    
    except (IOError, OSError) as e:
        # Handle corrupted images, unsupported formats, disk errors
        logger.error(f"Cannot read image file {image_path}: {type(e).__name__}: {str(e)}")
        return None
    
    except pytesseract.TesseractNotFoundError:
        logger.error(f"Tesseract OCR is not installed or not in PATH")
        logger.error(f"Please install Tesseract OCR: https://github.com/tesseract-ocr/tesseract")
        # This is a fatal error - re-raise to stop processing
        raise
        
    except Exception as e:
        # Handle any other unexpected errors
        logger.error(f"Unexpected error extracting text from {image_path}: {type(e).__name__}: {str(e)}")
        return None
