"""
Tests for comprehensive error handling in the Workshop Image Processor.

This test file verifies that the system handles various error conditions gracefully
and continues processing after individual image failures.
"""

import pytest
import tempfile
import sys
from pathlib import Path
from PIL import Image
from unittest.mock import patch, MagicMock
import logging

# Add src directory to path
sys.path.insert(0, str(Path(__file__).parent.parent / "src"))

from docusnap.main import main
from image_discovery import discover_images
from ocr_processor import extract_text_from_image
from markdown_generator import generate_markdown
from data_models import ImageResult, ProcessingResults
from datetime import datetime


def test_error_handling_continues_after_failure():
    """
    Test that processing continues after individual image failures.
    Validates Requirement 7.4: Processing continues even when some images fail.
    """
    with tempfile.TemporaryDirectory() as tmpdir:
        tmpdir_path = Path(tmpdir)
        
        # Create test images
        for i in range(3):
            img = Image.new('RGB', (100, 100), color='white')
            img.save(tmpdir_path / f"test_image_{i}.png")
        
        # Mock OCR to simulate failures
        def mock_extract_text(image_path):
            if "test_image_0" in str(image_path):
                raise IOError("Simulated corrupted image")
            elif "test_image_1" in str(image_path):
                return "Visit https://example.com"
            else:
                return None  # No text found
        
        with patch('ocr_processor.extract_text_from_image', side_effect=mock_extract_text):
            # Should not raise exception, should continue processing
            result = main(str(tmpdir_path))
            
            # Verify we got results back
            assert result is not None
            failed_count, total_images = result
            
            # Should have processed all 3 images
            assert total_images == 3
            # Should have 2 failures (corrupted + no text)
            assert failed_count == 2


def test_error_logging_to_console():
    """
    Test that errors are logged to console with appropriate details.
    Validates Requirement 7.2: Errors are recorded in output file.
    """
    with tempfile.TemporaryDirectory() as tmpdir:
        tmpdir_path = Path(tmpdir)
        
        # Create a test image
        img = Image.new('RGB', (100, 100), color='white')
        img.save(tmpdir_path / "test_image.png")
        
        # Mock OCR to raise an error
        with patch('ocr_processor.extract_text_from_image', side_effect=PermissionError("Access denied")):
            with patch('logging.Logger.error') as mock_error:
                result = main(str(tmpdir_path))
                
                # Verify error was logged
                assert mock_error.called
                # Check that error message contains relevant information
                error_calls = [str(call) for call in mock_error.call_args_list]
                assert any("Permission denied" in str(call) for call in error_calls)


def test_error_summary_in_markdown():
    """
    Test that error summary is included in markdown output.
    Validates Requirement 7.5: Summary of successful and failed operations.
    """
    with tempfile.TemporaryDirectory() as tmpdir:
        tmpdir_path = Path(tmpdir)
        
        # Create processing results with errors
        failed_result = ImageResult(
            image_path=Path("test_image_1.png"),
            success=False,
            error_message="OCR processing failed or no text found",
            extracted_text=None,
            urls=[],
            references=[],
            dois=[],
            processing_time=1.0
        )
        
        success_result = ImageResult(
            image_path=Path("test_image_2.png"),
            success=True,
            error_message=None,
            extracted_text="Test text",
            urls=["https://example.com"],
            references=[],
            dois=[],
            processing_time=1.0
        )
        
        results = ProcessingResults(
            folder_path=tmpdir_path,
            total_images=2,
            successful_images=1,
            failed_images=1,
            image_results=[failed_result, success_result],
            total_urls=1,
            total_references=0,
            total_dois=0,
            total_processing_time=2.0,
            timestamp=datetime.now()
        )
        
        output_path = tmpdir_path / "test_output.md"
        generate_markdown(results, output_path)
        
        # Read the generated markdown
        content = output_path.read_text(encoding='utf-8')
        
        # Verify error section is present
        assert "Processing Errors" in content
        assert "test_image_1.png" in content
        assert "OCR processing failed" in content
        assert "Total Failed Images" in content


def test_file_write_error_handling():
    """
    Test that file write failures are handled gracefully.
    Validates Requirement 7.3: File write operations report errors with details.
    """
    with tempfile.TemporaryDirectory() as tmpdir:
        tmpdir_path = Path(tmpdir)
        
        # Create a simple processing result
        results = ProcessingResults(
            folder_path=tmpdir_path,
            total_images=0,
            successful_images=0,
            failed_images=0,
            image_results=[],
            total_urls=0,
            total_references=0,
            total_dois=0,
            total_processing_time=0.0,
            timestamp=datetime.now()
        )
        
        # Try to write to an invalid path
        invalid_path = Path("/invalid/path/that/does/not/exist/output.md")
        
        with pytest.raises(IOError):
            generate_markdown(results, invalid_path)


def test_permission_error_handling():
    """
    Test that permission errors are handled appropriately.
    Validates Requirement 7.1: Corrupted/unreadable images are logged and processing continues.
    """
    with tempfile.TemporaryDirectory() as tmpdir:
        tmpdir_path = Path(tmpdir)
        
        # Create test images
        img = Image.new('RGB', (100, 100), color='white')
        img.save(tmpdir_path / "test_image.png")
        
        # Mock OCR to raise permission error
        with patch('ocr_processor.extract_text_from_image', side_effect=PermissionError("Access denied")):
            result = main(str(tmpdir_path))
            
            # Should complete without crashing
            assert result is not None
            failed_count, total_images = result
            assert failed_count == 1
            assert total_images == 1


if __name__ == "__main__":
    pytest.main([__file__, "-v"])
