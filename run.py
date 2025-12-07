#!/usr/bin/env python3
"""
Entry point script for DocuSnap.
This script allows running the application from the project root.
"""

import sys
from src.docusnap.main import main, setup_logging

if __name__ == "__main__":
    setup_logging()
    
    import argparse
    
    parser = argparse.ArgumentParser(
        description="Extract URLs, references, and citations from workshop presentation photographs.",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  python run.py /path/to/presentation/photos
  python run.py ./slide_images
  python run.py test_images
  
Supported image formats: JPEG, PNG, JPG, HEIC

Requirements:
  - Tesseract OCR must be installed on your system
  - Python 3.8 or higher
        """
    )
    
    parser.add_argument(
        "folder_path",
        type=str,
        help="Path to folder containing presentation images"
    )
    
    parser.add_argument(
        "--version",
        action="version",
        version="DocuSnap 1.0.0"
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
        import logging
        logging.info("\nProcessing interrupted by user")
        sys.exit(130)
    except ImportError as e:
        import logging
        logging.error(f"Missing required dependency: {e}")
        logging.error("Please install all required packages: pip install -r requirements.txt")
        sys.exit(3)
    except Exception as e:
        import logging
        logging.error(f"Fatal error: {e}")
        logging.error("Processing terminated due to unexpected error")
        sys.exit(1)
