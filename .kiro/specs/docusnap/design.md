# Design Document: DocuSnap

## Overview

DocuSnap is a command-line Python application that automates the extraction of URLs, references, and citations from presentation photographs. The name "DocuSnap" reflects its core purpose: documenting information from snapshots. The system uses Optical Character Recognition (OCR) to convert image text into machine-readable format, applies pattern matching to identify relevant information, and generates a well-formatted markdown file consolidating all findings.

The application will use Tesseract OCR (via pytesseract) for text extraction, regular expressions for pattern matching, and the Pillow library for image handling. The design emphasizes robustness, clear error handling, and user-friendly output.

## Architecture

The system follows a pipeline architecture with four main stages:

1. **Input Stage**: Validates folder path and discovers image files
2. **Processing Stage**: Applies OCR to extract text from each image
3. **Analysis Stage**: Identifies URLs, references, and citations using pattern matching
4. **Output Stage**: Generates formatted markdown file with consolidated results

```
[Folder Path] → [Image Discovery] → [OCR Processing] → [Pattern Analysis] → [Markdown Generation] → [Output File]
```

The architecture is modular, allowing each stage to be tested independently and enabling future enhancements (e.g., different OCR engines, additional pattern types).

## Components and Interfaces

### 1. Main Controller (`main.py`)

**Responsibility**: Orchestrates the overall workflow and handles command-line interface

**Interface**:
```python
def main(folder_path: str) -> None:
    """
    Main entry point for the application.
    
    Args:
        folder_path: Path to folder containing workshop images
    """
```

### 2. Image Discovery Module (`image_discovery.py`)

**Responsibility**: Validates folder path and identifies processable image files

**Interface**:
```python
def validate_folder(folder_path: str) -> bool:
    """
    Validates that the folder path exists and is accessible.
    
    Args:
        folder_path: Path to validate
        
    Returns:
        True if valid, False otherwise
    """

def discover_images(folder_path: str) -> List[Path]:
    """
    Discovers all supported image files in the folder.
    
    Args:
        folder_path: Path to search for images
        
    Returns:
        Sorted list of image file paths
    """
```

### 3. OCR Processor Module (`ocr_processor.py`)

**Responsibility**: Extracts text from images using Tesseract OCR

**Interface**:
```python
def extract_text_from_image(image_path: Path) -> Optional[str]:
    """
    Extracts text from an image using OCR.
    
    Args:
        image_path: Path to the image file
        
    Returns:
        Extracted text or None if extraction fails
    """

def preprocess_image(image: Image) -> Image:
    """
    Preprocesses image to improve OCR accuracy.
    
    Args:
        image: PIL Image object
        
    Returns:
        Preprocessed image
    """
```

### 4. Pattern Analyzer Module (`pattern_analyzer.py`)

**Responsibility**: Identifies URLs, references, and citations in extracted text

**Interface**:
```python
def extract_urls(text: str) -> List[str]:
    """
    Extracts URLs from text using pattern matching.
    
    Args:
        text: Text to analyze
        
    Returns:
        List of discovered URLs
    """

def extract_references(text: str) -> List[str]:
    """
    Extracts references and citations from text.
    
    Args:
        text: Text to analyze
        
    Returns:
        List of discovered references
    """

def extract_dois(text: str) -> List[str]:
    """
    Extracts DOI identifiers from text.
    
    Args:
        text: Text to analyze
        
    Returns:
        List of discovered DOIs
    """
```

### 5. Markdown Generator Module (`markdown_generator.py`)

**Responsibility**: Creates formatted markdown output file

**Interface**:
```python
def generate_markdown(results: ProcessingResults, output_path: Path) -> None:
    """
    Generates markdown file from processing results.
    
    Args:
        results: Consolidated processing results
        output_path: Path where markdown file should be written
    """

def format_image_section(image_result: ImageResult) -> str:
    """
    Formats results from a single image as markdown section.
    
    Args:
        image_result: Results from processing one image
        
    Returns:
        Formatted markdown string
    """
```

## Data Models

### ImageResult

Represents the processing results for a single image:

```python
@dataclass
class ImageResult:
    image_path: Path
    success: bool
    error_message: Optional[str]
    extracted_text: Optional[str]
    urls: List[str]
    references: List[str]
    dois: List[str]
    processing_time: float
```

### ProcessingResults

Represents the overall processing results:

```python
@dataclass
class ProcessingResults:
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
```

## Correctness Properties

*A property is a characteristic or behavior that should hold true across all valid executions of a system—essentially, a formal statement about what the system should do. Properties serve as the bridge between human-readable specifications and machine-verifiable correctness guarantees.*


### Property 1: Path validation correctness
*For any* folder path (valid or invalid), the validation function should correctly identify whether the path exists and is accessible, returning true for valid paths and false for invalid ones
**Validates: Requirements 1.1, 1.2**

### Property 2: Image file identification
*For any* folder containing mixed file types, the image discovery function should identify only files with supported image extensions (JPEG, PNG, JPG, HEIC) and ignore all other files
**Validates: Requirements 1.4**

### Property 3: Alphabetical processing order
*For any* set of image files, the processing order should always be alphabetical by filename, regardless of the order in which files are discovered
**Validates: Requirements 1.5**

### Property 4: OCR failure resilience
*For any* batch of images where some fail OCR processing, the system should continue processing all remaining images and not terminate early
**Validates: Requirements 2.2, 7.1, 7.4**

### Property 5: Data flow preservation
*For any* image where text is successfully extracted, that text should be available to the pattern analysis stage without loss or corruption
**Validates: Requirements 2.4**

### Property 6: URL extraction completeness
*For any* text containing URLs with various schemes (http, https, ftp, www), all valid URLs should be identified and extracted
**Validates: Requirements 3.1, 3.2, 3.5**

### Property 7: Duplicate URL preservation
*For any* set of processing results containing the same URL in multiple images, each occurrence should be preserved with its corresponding source image reference
**Validates: Requirements 3.4**

### Property 8: Reference extraction comprehensiveness
*For any* text containing citations in common formats (author-year, numbered, DOI), all references should be identified and extracted with their key components (authors, years, titles)
**Validates: Requirements 4.1, 4.2, 4.3**

### Property 9: Identifier extraction accuracy
*For any* text containing DOI or ISBN identifiers, all complete identifier strings should be captured without truncation
**Validates: Requirements 4.4, 4.5**

### Property 10: Output file generation
*For any* completed processing run, a markdown file should be created in the source folder with a unique timestamp-based filename
**Validates: Requirements 5.1, 5.2**

### Property 11: Content organization by source
*For any* set of processed images, the generated markdown should contain sections organized by source image, with each section including the image filename and grouping URLs separately from references
**Validates: Requirements 5.3, 5.4, 6.2, 6.3**

### Property 12: Markdown syntax validity
*For any* generated output file, all URLs should be formatted as valid markdown links and all structural elements (headers, lists) should use proper markdown syntax
**Validates: Requirements 6.1, 6.4**

### Property 13: Summary accuracy
*For any* processing run, the summary section should accurately reflect the total number of images processed, successful operations, failed operations, and total items found
**Validates: Requirements 6.5, 7.5**

### Property 14: Error recovery and reporting
*For any* processing run with errors (corrupted images, OCR failures, write failures), the system should log each error with specific details and continue processing valid images
**Validates: Requirements 7.2, 7.3**

### Property 15: Progress reporting completeness
*For any* batch of images being processed, progress output should be generated for each image showing completion status and items found
**Validates: Requirements 8.2, 8.3**

## Error Handling

The system implements a multi-layered error handling strategy:

### Input Validation Errors
- Invalid folder paths: Display clear error message and exit with code 1
- Empty folders: Display informative message and exit with code 0
- Permission errors: Display error with path details and exit with code 1

### Processing Errors
- Corrupted image files: Log error, mark image as failed, continue processing
- OCR failures: Log error, mark image as failed, continue processing
- Pattern matching errors: Log warning, return empty results for that pattern type

### Output Errors
- File write failures: Display error with full path and permission details, exit with code 1
- Disk space errors: Display error with space requirements, exit with code 1

### Error Logging
All errors are logged to both console (for immediate feedback) and included in the processing results (for the markdown summary). Each error includes:
- Timestamp
- Error type
- Affected file/component
- Specific error message
- Suggested resolution (when applicable)

## Testing Strategy

### Unit Testing

Unit tests will verify individual components in isolation:

**Image Discovery Module**:
- Test folder validation with valid/invalid paths
- Test image file identification with mixed file types
- Test alphabetical sorting of discovered files

**OCR Processor Module**:
- Test text extraction with sample images
- Test error handling with corrupted images
- Test preprocessing functions

**Pattern Analyzer Module**:
- Test URL extraction with various URL formats
- Test reference extraction with different citation styles
- Test DOI and ISBN extraction

**Markdown Generator Module**:
- Test markdown formatting functions
- Test section generation
- Test summary generation

### Property-Based Testing

Property-based tests will verify universal properties using the Hypothesis library for Python. Each test will:
- Generate random inputs within valid domains
- Execute the function under test
- Verify the correctness property holds
- Run a minimum of 100 iterations per property

**Testing Framework**: Hypothesis (Python property-based testing library)

**Key Properties to Test**:
- Path validation correctness (Property 1)
- Image file identification (Property 2)
- Alphabetical ordering (Property 3)
- URL extraction completeness (Property 6)
- Duplicate preservation (Property 7)
- Reference extraction (Property 8)
- Markdown syntax validity (Property 12)
- Summary accuracy (Property 13)

### Integration Testing

Integration tests will verify end-to-end workflows:
- Complete processing pipeline with sample workshop images
- Error recovery with mixed valid/invalid images
- Output file generation and content verification

### Test Data

Test suite will include:
- Sample workshop images with known content
- Images with various URL formats
- Images with different citation styles
- Corrupted/invalid image files for error testing
- Edge cases (empty images, very large images, unusual formats)

## Implementation Notes

### OCR Configuration

Tesseract will be configured with:
- Language: English (eng)
- Page segmentation mode: Auto (PSM 3)
- OCR Engine Mode: LSTM neural net (OEM 1)

Image preprocessing steps:
1. Convert to grayscale
2. Apply adaptive thresholding
3. Denoise using median filter
4. Resize if resolution is too low

### Pattern Matching

**URL Patterns**:
```python
# Comprehensive URL regex supporting http, https, ftp, www
URL_PATTERN = r'(?:(?:https?|ftp):\/\/|www\.)[^\s/$.?#].[^\s]*'
```

**DOI Pattern**:
```python
# Standard DOI format: 10.xxxx/xxxxx
DOI_PATTERN = r'10\.\d{4,}/[^\s]+'
```

**ISBN Pattern**:
```python
# ISBN-10 and ISBN-13 formats
ISBN_PATTERN = r'ISBN[-\s]?(?:97[89][-\s]?)?\d{1,5}[-\s]?\d{1,7}[-\s]?\d{1,7}[-\s]?[\dX]'
```

**Citation Patterns**:
- Author-year: `(Author et al., YYYY)`
- Numbered: `[1]`, `[12]`
- Bibliographic: Author names followed by year and title

### Dependencies

Required Python packages:
- `pytesseract`: Tesseract OCR wrapper
- `Pillow (PIL)`: Image processing
- `hypothesis`: Property-based testing
- `pytest`: Unit testing framework

System requirements:
- Tesseract OCR engine installed
- Python 3.8 or higher

### Virtual Environment Setup

To avoid dependency conflicts with other Python projects, it is recommended to use a virtual environment named `workshop-image`:

**Create virtual environment:**
```bash
# Windows
python -m venv workshop-image

# macOS/Linux
python3 -m venv workshop-image
```

**Activate virtual environment:**
```bash
# Windows PowerShell
.\workshop-image\Scripts\Activate.ps1

# Windows CMD
.\workshop-image\Scripts\activate.bat

# macOS/Linux
source workshop-image/bin/activate
```

**Install dependencies:**
```bash
pip install -r requirements.txt
```

**Deactivate when done:**
```bash
deactivate
```

The virtual environment isolates project dependencies and prevents conflicts with system-wide Python packages.

### Project Structure

The application follows a standard Python package structure:

```
docusnap/
├── src/
│   └── docusnap/                 # Main application package
│       ├── __init__.py          # Package initialization and exports
│       ├── main.py              # Main orchestration logic
│       ├── data_models.py       # Data structures (ImageResult, ProcessingResults)
│       ├── image_discovery.py   # Folder validation and image discovery
│       ├── ocr_processor.py     # OCR text extraction with Tesseract
│       ├── pattern_analyzer.py  # URL and reference pattern matching
│       └── markdown_generator.py # Markdown output generation
├── tests/                        # Test suite
│   ├── __init__.py
│   ├── test_error_handling.py
│   ├── test_main_integration.py
│   ├── test_pattern_analyzer.py
│   └── test_pattern_simple.py
├── scripts/                      # Utility scripts
│   ├── create_test_images.py
│   └── demo_pattern_analyzer.py
├── test_images/                  # Test data
├── workshop-image/               # Virtual environment
├── run.py                       # Application entry point
├── requirements.txt             # Python dependencies
└── README.md                    # Documentation
```

**Entry Point**: `run.py` serves as the main entry point, importing and calling the `main()` function from `src/docusnap/main.py`. This separation allows the core logic to be reusable as a Python package while providing a convenient command-line interface.

**Module Organization**: All source code is organized under `src/docusnap/` as a proper Python package, making it easy to import and reuse components. Tests are separated into their own directory for clarity.

### Performance Considerations

- Images are processed sequentially (parallel processing can be added in future)
- Large images (>10MB) are resized before OCR to improve performance
- OCR timeout set to 30 seconds per image to prevent hanging
- Memory-efficient: Images are loaded and processed one at a time

### Output Format Example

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

## Image: presentation_slide_002.jpg

### URLs
- [www.conference2024.org](www.conference2024.org)

### References
- [1] Johnson, A. (2023). Data Science Fundamentals
- ISBN: 978-0-123456-78-9

---

## Processing Errors

- **presentation_slide_015.jpg**: OCR processing failed - image corrupted or unreadable

---

**Total Processing Time**: 45.3 seconds
```
