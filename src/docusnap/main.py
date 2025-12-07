#!/usr/bin/env python3
"""
DocuSnap
Automates extraction of URLs, references, and citations from presentation photographs.
Document information from snapshots - quickly and accurately.
"""

import argparse
import logging
import sys
from pathlib import Path


def setup_logging():
    """Configure basic logging for the application."""
    logging.basicConfig(
        level=logging.INFO,
        format='%(asctime)s - %(levelname)s - %(message)s',
        datefmt='%Y-%m-%d %H:%M:%S'
    )


def main(folder_path: str, output_filename: str = None) -> None:
    """
    Main entry point for DocuSnap.
    
    Orchestrates the complete workflow:
    1. Validates folder and discovers images
    2. Processes each image with OCR
    3. Analyzes extracted text for patterns
    4. Generates markdown output with results
    
    Args:
        folder_path: Path to folder containing presentation images
        output_filename: Optional custom output filename
    """
    import time
    from datetime import datetime
    from pathlib import Path
    from .image_discovery import validate_folder, discover_images
    from .ocr_processor import extract_text_from_image
    from .pattern_analyzer import extract_urls, extract_references, extract_dois
    from .markdown_generator import generate_markdown
    from .data_models import ImageResult, ProcessingResults
    
    logger = logging.getLogger(__name__)
    start_time = time.time()
    
    logger.info("=" * 60)
    logger.info("DocuSnap - Document from Snapshots")
    logger.info("=" * 60)
    logger.info(f"Processing folder: {folder_path}")
    logger.info("")
    
    # Step 1: Validate folder and discover images
    logger.info("Step 1: Discovering images...")
    
    if not validate_folder(folder_path):
        logger.error(f"Error: Invalid or inaccessible folder path: {folder_path}")
        logger.error("Please check that the path exists and you have permission to access it.")
        sys.exit(1)
    
    try:
        image_paths = discover_images(folder_path)
    except FileNotFoundError as e:
        logger.error(f"Error: {e}")
        logger.info("No images to process. Exiting.")
        sys.exit(0)
    except PermissionError as e:
        logger.error(f"Permission error: {e}")
        logger.error("Please check that you have permission to access this folder.")
        sys.exit(1)
    except Exception as e:
        logger.error(f"Error discovering images: {e}")
        sys.exit(1)
    
    # Display total images found
    total_images = len(image_paths)
    logger.info(f"Found {total_images} image(s) to process")
    logger.info("")
    
    # Step 2-3: Process each image with OCR and pattern analysis
    logger.info("Step 2-3: Processing images...")
    logger.info("")
    
    image_results = []
    successful_count = 0
    failed_count = 0
    
    for idx, image_path in enumerate(image_paths, 1):
        image_start_time = time.time()
        
        # Progress indicator
        logger.info(f"[{idx}/{total_images}] Processing: {image_path.name}")
        
        try:
            # Extract text using OCR
            try:
                extracted_text = extract_text_from_image(image_path)
            except Exception as ocr_error:
                # Check if this is a Tesseract not found error
                if "TesseractNotFoundError" in str(type(ocr_error).__name__):
                    logger.error("Tesseract OCR is not installed or not in PATH")
                    logger.error("Please install Tesseract: https://github.com/tesseract-ocr/tesseract")
                    sys.exit(3)
                raise
            
            if extracted_text is None:
                # OCR failed or no text found
                result = ImageResult(
                    image_path=image_path,
                    success=False,
                    error_message="OCR processing failed or no text found",
                    extracted_text=None,
                    urls=[],
                    references=[],
                    dois=[],
                    processing_time=time.time() - image_start_time
                )
                failed_count += 1
                logger.warning(f"  └─ No text extracted")
            else:
                # Analyze extracted text for patterns
                urls = extract_urls(extracted_text)
                references = extract_references(extracted_text)
                dois = extract_dois(extracted_text)
                
                result = ImageResult(
                    image_path=image_path,
                    success=True,
                    error_message=None,
                    extracted_text=extracted_text,
                    urls=urls,
                    references=references,
                    dois=dois,
                    processing_time=time.time() - image_start_time
                )
                successful_count += 1
                
                # Display items found
                items_found = len(urls) + len(references) + len(dois)
                logger.info(f"  └─ Found {items_found} item(s): {len(urls)} URL(s), {len(references)} reference(s), {len(dois)} DOI(s)")
            
            image_results.append(result)
            
        except PermissionError as e:
            # Permission denied when accessing image file
            error_msg = f"Permission denied: Cannot read image file"
            logger.error(f"  └─ {error_msg}: {e}")
            result = ImageResult(
                image_path=image_path,
                success=False,
                error_message=error_msg,
                extracted_text=None,
                urls=[],
                references=[],
                dois=[],
                processing_time=time.time() - image_start_time
            )
            failed_count += 1
            image_results.append(result)
        except FileNotFoundError as e:
            # Image file was deleted or moved during processing
            error_msg = f"Image file not found (may have been moved or deleted)"
            logger.error(f"  └─ {error_msg}")
            result = ImageResult(
                image_path=image_path,
                success=False,
                error_message=error_msg,
                extracted_text=None,
                urls=[],
                references=[],
                dois=[],
                processing_time=time.time() - image_start_time
            )
            failed_count += 1
            image_results.append(result)
        except Exception as e:
            # Unexpected error during processing (corrupted image, OCR failure, etc.)
            error_msg = f"{type(e).__name__}: {str(e)}"
            logger.error(f"  └─ Unexpected error: {error_msg}")
            result = ImageResult(
                image_path=image_path,
                success=False,
                error_message=error_msg,
                extracted_text=None,
                urls=[],
                references=[],
                dois=[],
                processing_time=time.time() - image_start_time
            )
            failed_count += 1
            image_results.append(result)
        
        logger.info("")
    
    # Calculate totals
    total_urls = sum(len(r.urls) for r in image_results)
    total_references = sum(len(r.references) for r in image_results)
    total_dois = sum(len(r.dois) for r in image_results)
    total_processing_time = time.time() - start_time
    
    # Create processing results object
    processing_results = ProcessingResults(
        folder_path=Path(folder_path),
        total_images=total_images,
        successful_images=successful_count,
        failed_images=failed_count,
        image_results=image_results,
        total_urls=total_urls,
        total_references=total_references,
        total_dois=total_dois,
        total_processing_time=total_processing_time,
        timestamp=datetime.now()
    )
    
    # Step 4: Generate markdown output
    logger.info("Step 4: Generating markdown output...")
    
    # Determine output filename
    if output_filename:
        output_path = Path(folder_path) / output_filename
    else:
        # Generate timestamp-based filename
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        output_path = Path(folder_path) / f"workshop_results_{timestamp}.md"
    
    try:
        generate_markdown(processing_results, output_path)
        logger.info(f"Successfully created output file: {output_path}")
    except PermissionError as e:
        logger.error(f"Permission denied: Cannot write to {output_path}")
        logger.error(f"Details: {e}")
        logger.error("Please check that you have write permissions for this location.")
        sys.exit(2)
    except OSError as e:
        # Handles disk space, invalid path, and other OS-level errors
        if e.errno == 28:  # ENOSPC - No space left on device
            logger.error(f"Disk space error: Not enough space to write output file")
            logger.error(f"Output file location: {output_path}")
            logger.error("Please free up disk space and try again.")
        else:
            logger.error(f"File system error: Cannot write to {output_path}")
            logger.error(f"Details: {e}")
        sys.exit(2)
    except IOError as e:
        logger.error(f"I/O error writing output file: {output_path}")
        logger.error(f"Details: {e}")
        logger.error("Failed to write output file. Check disk space and permissions.")
        sys.exit(2)
    except Exception as e:
        logger.error(f"Unexpected error generating output file: {e}")
        logger.error(f"Output path: {output_path}")
        sys.exit(1)
    
    # Final summary
    logger.info("")
    logger.info("=" * 60)
    logger.info("Processing Complete!")
    logger.info("=" * 60)
    logger.info(f"Total images processed: {total_images}")
    logger.info(f"  Successful: {successful_count}")
    logger.info(f"  Failed: {failed_count}")
    
    # Show error summary if there were failures
    if failed_count > 0:
        logger.warning("")
        logger.warning("Error Summary:")
        error_types = {}
        for result in image_results:
            if not result.success:
                error_type = result.error_message.split(':')[0] if ':' in result.error_message else result.error_message
                error_types[error_type] = error_types.get(error_type, 0) + 1
        
        for error_type, count in error_types.items():
            logger.warning(f"  {error_type}: {count} image(s)")
        logger.warning("  (See output file for detailed error information)")
    
    logger.info("")
    logger.info(f"Total items found: {total_urls + total_references + total_dois}")
    logger.info(f"  URLs: {total_urls}")
    logger.info(f"  References: {total_references}")
    logger.info(f"  DOIs: {total_dois}")
    logger.info(f"Output file: {output_path}")
    logger.info(f"Processing time: {total_processing_time:.1f} seconds")
    logger.info("=" * 60)
    
    # Exit with appropriate code based on failure rate
    # Note: We don't call sys.exit() here to allow tests to run properly
    # The exit code is handled by the caller in __main__
    return failed_count, total_images


if __name__ == "__main__":
    setup_logging()
    
    parser = argparse.ArgumentParser(
        description="Extract URLs, references, and citations from workshop presentation photographs.",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  python main.py /path/to/workshop/photos
  python main.py ./workshop_images
  
Supported image formats: JPEG, PNG, JPG, HEIC

Requirements:
  - Tesseract OCR must be installed on your system
  - Python 3.8 or higher
        """
    )
    
    parser.add_argument(
        "folder_path",
        type=str,
        help="Path to folder containing workshop images"
    )
    
    parser.add_argument(
        "--version",
        action="version",
        version="Workshop Image Processor 1.0.0"
    )
    
    parser.add_argument(
        "-o", "--output",
        type=str,
        help="Custom output filename (optional, defaults to timestamp-based name)",
        default=None
    )
    
    args = parser.parse_args()
    
    try:
        result = main(args.folder_path, args.output)
        
        # Handle exit codes based on results
        if result:
            failed_count, total_images = result
            if failed_count == total_images:
                # All images failed
                sys.exit(1)
            # Otherwise exit with 0 (success or partial success)
        
        sys.exit(0)
        
    except KeyboardInterrupt:
        logging.info("\nProcessing interrupted by user")
        sys.exit(130)
    except ImportError as e:
        logging.error(f"Missing required dependency: {e}")
        logging.error("Please install all required packages: pip install -r requirements.txt")
        sys.exit(3)
    except Exception as e:
        logging.error(f"Fatal error: {e}")
        logging.error("Processing terminated due to unexpected error")
        sys.exit(1)
