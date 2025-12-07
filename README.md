# DocuSnap

**Document information from snapshots - quickly and accurately.**

A Python command-line tool that automates the extraction of URLs, references, and citations from presentation photographs. Uses OCR to convert image text into machine-readable format and generates a consolidated markdown file with all findings.

## Features

- **Automatic Text Extraction**: Uses Tesseract OCR to extract text from presentation photos
- **Pattern Recognition**: Identifies URLs, DOIs, ISBNs, and academic citations
- **Multiple Citation Formats**: Recognizes author-year, numbered references, and bibliographic entries
- **Error Resilience**: Continues processing even if individual images fail
- **Progress Tracking**: Real-time feedback on processing status
- **Markdown Output**: Generates well-formatted, organized markdown files
- **Duplicate Preservation**: Maintains all URL occurrences with source references

## Requirements

### System Requirements

- **Python**: 3.8 or higher
- **Tesseract OCR**: Must be installed on your system

### Python Dependencies

- `pytesseract` (>=0.3.10) - Python wrapper for Tesseract
- `Pillow` (>=8.0.0, <10.0.0) - Image processing
- `hypothesis` (>=6.0.0, <7.0.0) - Property-based testing (development)
- `pytest` (>=6.0.0, <8.0.0) - Testing framework (development)

## Installation

### 1. Install Tesseract OCR

Tesseract must be installed before using this tool.

#### Windows

Download and install from: https://github.com/UB-Mannheim/tesseract/wiki

Or using Chocolatey:
```bash
choco install tesseract
```

#### macOS

Using Homebrew:
```bash
brew install tesseract
```

#### Linux (Ubuntu/Debian)

```bash
sudo apt-get update
sudo apt-get install tesseract-ocr
```

#### Linux (Fedora/RHEL)

```bash
sudo dnf install tesseract
```

#### Verify Installation

After installation, verify Tesseract is accessible:
```bash
tesseract --version
```

You should see output showing the Tesseract version.

### 2. Set Up Virtual Environment (Recommended)

It's recommended to use a virtual environment to avoid dependency conflicts with other Python projects.

#### Create Virtual Environment

**Windows (PowerShell/CMD):**
```bash
python -m venv workshop-image
```

**macOS/Linux:**
```bash
python3 -m venv workshop-image
```

#### Activate Virtual Environment

**Windows (PowerShell):**
```bash
.\workshop-image\Scripts\Activate.ps1
```

**Windows (CMD):**
```bash
.\workshop-image\Scripts\activate.bat
```

**macOS/Linux:**
```bash
source workshop-image/bin/activate
```

You should see `(workshop-image)` prefix in your terminal prompt when activated.

### 3. Install Python Dependencies

With the virtual environment activated, install the required Python packages:

```bash
pip install -r requirements.txt
```

#### Deactivate Virtual Environment

When you're done working on the project:

```bash
deactivate
```

## Usage

### Basic Usage

**Note**: If using a virtual environment, make sure to activate it first (see Installation section).

Process all images in a folder:

```bash
python run.py /path/to/presentation/photos
```

**With virtual environment:**
```bash
# Windows PowerShell
.\workshop-image\Scripts\Activate.ps1
python run.py /path/to/presentation/photos

# macOS/Linux
source workshop-image/bin/activate
python run.py /path/to/presentation/photos
```

### Custom Output Filename

Specify a custom output filename:

```bash
python run.py /path/to/presentation/photos --output my_results.md
```

or using the short form:

```bash
python run.py /path/to/presentation/photos -o my_results.md
```

### Examples

Process images in the current directory:
```bash
python run.py .
```

Process images in a specific folder:
```bash
python run.py ./slide_images
```

Process test images:
```bash
python run.py test_images
```

### Command-Line Options

```
positional arguments:
  folder_path           Path to folder containing presentation images

optional arguments:
  -h, --help            Show help message and exit
  --version             Show program version and exit
  -o OUTPUT, --output OUTPUT
                        Custom output filename (optional, defaults to timestamp-based name)
```

## Supported Image Formats

The tool processes the following image formats:

- **JPEG** (.jpg, .jpeg)
- **PNG** (.png)
- **HEIC** (.heic) - Common on iOS devices

Images are processed in alphabetical order by filename.

## Output Format

The tool generates a markdown file with the following structure:

```markdown
# DocuSnap Processing Results

**Generated**: 2025-12-07 14:30:45
**Total Images Processed**: 15
**Successful**: 14
**Failed**: 1
**Total URLs Found**: 23
**Total References Found**: 18

---

## Image: presentation_slide_001.jpg

### URLs
- [https://example.com/resource](https://example.com/resource)
- [https://github.com/project/repo](https://github.com/project/repo)

### References
- Smith et al., 2024. "Machine Learning Applications"
- DOI: 10.1234/example.2024

---

## Processing Errors

- **presentation_slide_015.jpg**: OCR processing failed - image corrupted

---

**Total Processing Time**: 45.3 seconds
```

## What Gets Extracted

### URLs
- HTTP and HTTPS URLs
- FTP URLs
- URLs starting with www
- Complex URLs with query parameters and fragments

### References and Citations
- **Author-year format**: (Smith et al., 2024)
- **Numbered references**: [1], [12]
- **Bibliographic entries**: Full citations with authors, years, and titles
- **DOI identifiers**: 10.xxxx/xxxxx format
- **ISBN numbers**: Both ISBN-10 and ISBN-13 formats

## Limitations

### Image Quality
- OCR accuracy depends on image quality, resolution, and lighting
- Blurry or low-resolution images may produce poor results
- Text at extreme angles may not be recognized

### Text Recognition
- Works best with printed text in standard fonts
- Handwritten text may not be recognized accurately
- Very small text may be missed

### Pattern Matching
- URLs split across multiple lines may not be reconstructed correctly
- Non-standard citation formats may not be recognized
- Special characters in URLs may cause extraction issues

### Performance
- Large images (>10MB) are automatically resized for performance
- Processing time: approximately 2-5 seconds per image
- Timeout: 30 seconds per image to prevent hanging

### File Size
- Very large image collections may take significant time to process
- Memory usage scales with image size (images processed one at a time)

## Error Handling

The tool handles various error conditions gracefully:

### Input Errors
- **Invalid folder path**: Clear error message, exits with code 1
- **Empty folder**: Informative message, exits with code 0
- **Permission denied**: Error with path details, exits with code 1

### Processing Errors
- **Corrupted images**: Logged, marked as failed, processing continues
- **OCR failures**: Logged, marked as failed, processing continues
- **Missing Tesseract**: Clear installation instructions, exits with code 3

### Output Errors
- **Write permission denied**: Error with location details, exits with code 2
- **Disk space full**: Error with space requirements, exits with code 2

All errors are logged to the console and included in the markdown output summary.

## Exit Codes

- **0**: Success (all images processed or partial success)
- **1**: General error (invalid path, all images failed)
- **2**: Output file error (permission denied, disk space)
- **3**: Missing dependency (Tesseract not installed)
- **130**: User interrupted (Ctrl+C)

## Testing

### Run All Tests

**Note**: Activate the virtual environment first if you're using one.

```bash
pytest
```

**With virtual environment:**
```bash
# Windows PowerShell
.\workshop-image\Scripts\Activate.ps1
pytest

# macOS/Linux
source workshop-image/bin/activate
pytest
```

### Run Specific Test Files

```bash
pytest test_pattern_analyzer.py
pytest test_main_integration.py
```

### Run with Test Images

The `test_images/` directory contains 15 sample images for testing:

```bash
python run.py test_images
```

Expected results:
- Total Images: 15
- Successful: 13
- Failed: 2 (empty and corrupted images)
- URLs: ~13
- References: ~21
- DOIs: ~3

See `test_images/README.md` for details on each test image.

## Project Structure

```
docusnap/
├── src/                          # Source code
│   └── docusnap/                 # Main package
│       ├── __init__.py
│       ├── main.py              # Main orchestration logic
│       ├── data_models.py       # Data structures
│       ├── image_discovery.py   # Folder validation and image discovery
│       ├── ocr_processor.py     # OCR text extraction
│       ├── pattern_analyzer.py  # URL and reference pattern matching
│       └── markdown_generator.py # Output file generation
├── tests/                        # Test files
│   ├── __init__.py
│   ├── test_error_handling.py
│   ├── test_main_integration.py
│   ├── test_pattern_analyzer.py
│   └── test_pattern_simple.py
├── scripts/                      # Utility scripts
│   ├── create_test_images.py
│   └── demo_pattern_analyzer.py
├── test_images/                  # Sample test images
│   ├── README.md
│   └── *.jpg                    # Test image files
├── workshop-image/               # Virtual environment (created during setup)
├── .kiro/specs/                 # Design specifications
│   └── docusnap/
│       ├── requirements.md
│       ├── design.md
│       └── tasks.md
├── run.py                       # Entry point script
├── README.md                    # This file
├── requirements.txt             # Python dependencies
└── TEST_DATA_DOCUMENTATION.md   # Test data documentation
```

## Troubleshooting

### "Tesseract not found" Error

**Problem**: `TesseractNotFoundError` when running the tool

**Solution**: 
1. Install Tesseract OCR (see Installation section)
2. Ensure Tesseract is in your system PATH
3. On Windows, you may need to add the installation directory to PATH manually

### No Text Extracted from Images

**Problem**: OCR returns no text from clear images

**Solution**:
1. Check image quality and resolution
2. Ensure text is clearly visible and not too small
3. Try preprocessing images (increase contrast, convert to grayscale)
4. Verify Tesseract is working: `tesseract --version`

### Permission Denied Errors

**Problem**: Cannot read images or write output file

**Solution**:
1. Check folder permissions
2. Ensure you have read access to image files
3. Ensure you have write access to the output folder
4. Try running from a different directory

### Slow Processing

**Problem**: Processing takes a long time

**Solution**:
1. Large images are automatically resized, but very high-resolution images still take time
2. Consider reducing image resolution before processing
3. Process smaller batches of images
4. OCR is CPU-intensive; performance depends on your hardware

### Missing Dependencies

**Problem**: `ImportError` when running the tool

**Solution**:
1. Ensure virtual environment is activated (if using one)
2. Install dependencies:
```bash
pip install -r requirements.txt
```

**With virtual environment:**
```bash
# Windows PowerShell
.\workshop-image\Scripts\Activate.ps1
pip install -r requirements.txt

# macOS/Linux
source workshop-image/bin/activate
pip install -r requirements.txt
```

## Development

### Running Property-Based Tests

The project includes property-based tests using Hypothesis:

```bash
pytest test_pattern_analyzer.py -v
```

### Code Structure

The codebase follows a modular pipeline architecture:
1. **Image Discovery**: Validates paths and finds images
2. **OCR Processing**: Extracts text from images
3. **Pattern Analysis**: Identifies URLs, references, citations
4. **Markdown Generation**: Creates formatted output

Each module can be tested independently.

## Contributing

When contributing to this project:

1. Follow the existing code structure and style
2. Add tests for new functionality
3. Update documentation for new features
4. Ensure all tests pass before submitting

## License

This project is provided as-is for educational and personal use.

## Version

Current version: 1.0.0

## Support

For issues, questions, or contributions, please refer to the project documentation in `.kiro/specs/docusnap/`.

