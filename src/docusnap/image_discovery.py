# Image Discovery Module
# Validates folder paths and identifies processable image files

from pathlib import Path
from typing import List
import os


def validate_folder(folder_path: str) -> bool:
    """
    Validates that the folder path exists and is accessible.
    
    Args:
        folder_path: Path to validate
        
    Returns:
        True if valid, False otherwise
    """
    try:
        path = Path(folder_path)
        # Check if path exists
        if not path.exists():
            return False
        # Check if it's a directory
        if not path.is_dir():
            return False
        # Check if it's accessible (try to list contents)
        list(path.iterdir())
        return True
    except (PermissionError, OSError):
        return False


def discover_images(folder_path: str) -> List[Path]:
    """
    Discovers all supported image files in the folder.
    Supported formats: JPEG, PNG, JPG, HEIC
    
    Args:
        folder_path: Path to search for images
        
    Returns:
        Sorted list of image file paths (alphabetically by filename)
        
    Raises:
        ValueError: If folder path is invalid or inaccessible
        FileNotFoundError: If folder contains no image files
        PermissionError: If folder cannot be accessed due to permissions
    """
    # Validate folder first
    if not validate_folder(folder_path):
        raise ValueError(f"Invalid or inaccessible folder path: {folder_path}")
    
    try:
        path = Path(folder_path)
        
        # Supported image extensions
        supported_extensions = {'.jpeg', '.jpg', '.png', '.heic', '.JPEG', '.JPG', '.PNG', '.HEIC'}
        
        # Find all image files
        image_files = []
        for file_path in path.iterdir():
            try:
                if file_path.is_file() and file_path.suffix in supported_extensions:
                    image_files.append(file_path)
            except (PermissionError, OSError) as e:
                # Log but continue if we can't access a specific file
                import logging
                logger = logging.getLogger(__name__)
                logger.warning(f"Cannot access file {file_path}: {e}")
                continue
        
        # Check if any images were found
        if not image_files:
            raise FileNotFoundError(f"No supported image files found in folder: {folder_path}")
        
        # Sort alphabetically by filename
        image_files.sort(key=lambda p: p.name.lower())
        
        return image_files
    
    except PermissionError as e:
        raise PermissionError(f"Permission denied accessing folder: {folder_path}")
    except FileNotFoundError:
        # Re-raise FileNotFoundError as-is (already raised above)
        raise
    except Exception as e:
        raise RuntimeError(f"Error discovering images in {folder_path}: {type(e).__name__}: {str(e)}")
