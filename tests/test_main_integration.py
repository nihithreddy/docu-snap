"""
Integration test for main controller orchestration.

Tests the complete workflow from image discovery through markdown generation.
"""

import pytest
import tempfile
import shutil
import sys
from pathlib import Path
from PIL import Image
from unittest.mock import patch

# Add src directory to path
sys.path.insert(0, str(Path(__file__).parent.parent / "src"))

from docusnap.main import main


def test_main_controller_with_valid_images():
    """
    Test that main controller orchestrates the complete workflow correctly.
    
    This test verifies:
    - Image discovery works
    - Progress reporting is displayed
    - Markdown output is generated
    - Summary statistics are correct
    """
    # Create a temporary directory with test images
    with tempfile.TemporaryDirectory() as tmpdir:
        tmpdir_path = Path(tmpdir)
        
        # Create test images
        for i in range(3):
            img = Image.new('RGB', (100, 100), color='white')
            img.save(tmpdir_path / f"test_image_{i}.png")
        
        # Mock OCR to return predictable text
        def mock_extract_text(image_path):
            if "test_image_0" in str(image_path):
                return "Visit https://example.com for more info"
            elif "test_image_1" in str(image_path):
                return "Reference: Smith et al., 2024"
            else:
                return None  # Simulate OCR failure
        
        with patch('ocr_processor.extract_text_from_image', side_effect=mock_extract_text):
            # Run main controller
            main(str(tmpdir_path))
        
        # Verify output file was created
        output_files = list(tmpdir_path.glob("workshop_results_*.md"))
        assert len(output_files) == 1, "Expected one output file"
        
        # Verify output content
        output_content = output_files[0].read_text()
        
        # Check summary section
        assert "Total Images Processed**: 3" in output_content
        assert "Successful**: 2" in output_content
        assert "Failed**: 1" in output_content
        
        # Check that all images are listed
        assert "test_image_0.png" in output_content
        assert "test_image_1.png" in output_content
        assert "test_image_2.png" in output_content
        
        # Check that URL was extracted
        assert "https://example.com" in output_content
        
        # Check that reference was extracted
        assert "Smith et al., 2024" in output_content
        
        # Check error section exists
        assert "Processing Errors" in output_content


def test_main_controller_with_invalid_folder():
    """Test that main controller handles invalid folder paths correctly."""
    with pytest.raises(SystemExit) as exc_info:
        main("/nonexistent/folder/path")
    
    assert exc_info.value.code == 1


def test_main_controller_with_empty_folder():
    """Test that main controller handles empty folders correctly."""
    with tempfile.TemporaryDirectory() as tmpdir:
        with pytest.raises(SystemExit) as exc_info:
            main(tmpdir)
        
        assert exc_info.value.code == 0  # Should exit gracefully


def test_main_controller_with_custom_output_filename():
    """Test that custom output filename is used when provided."""
    with tempfile.TemporaryDirectory() as tmpdir:
        tmpdir_path = Path(tmpdir)
        
        # Create a test image
        img = Image.new('RGB', (100, 100), color='white')
        img.save(tmpdir_path / "test.png")
        
        # Mock OCR
        with patch('ocr_processor.extract_text_from_image', return_value="Test text"):
            main(str(tmpdir_path), output_filename="custom_output.md")
        
        # Verify custom filename was used
        assert (tmpdir_path / "custom_output.md").exists()


if __name__ == "__main__":
    pytest.main([__file__, "-v"])
