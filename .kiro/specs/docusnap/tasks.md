# Implementation Plan

- [x] 1. Set up project structure and dependencies





  - Create proper Python package structure (src/docusnap/)
  - Create directory structure for modules (image_discovery, ocr_processor, pattern_analyzer, markdown_generator)
  - Create separate directories for tests/ and scripts/
  - Create requirements.txt with pytesseract, Pillow, hypothesis, pytest
  - Create virtual environment named 'workshop-image' for dependency isolation
  - Create run.py entry point script in project root
  - Create main.py with orchestration logic in src/docusnap/
  - Set up basic logging configuration
  - Add __init__.py files for proper package structure
  - _Requirements: 8.1, 8.2_

- [x] 2. Implement data models





  - Create ImageResult dataclass with all required fields
  - Create ProcessingResults dataclass with summary fields
  - _Requirements: 5.3, 6.5_

- [ ]* 2.1 Write property test for data models
  - **Property 5: Data flow preservation**
  - **Validates: Requirements 2.4**

- [ ] 3. Implement image discovery module









  - Write validate_folder function to check path existence and accessibility
  - Write discover_images function to find supported image formats (JPEG, PNG, JPG, HEIC)
  - Implement alphabetical sorting of discovered files
  - Add error handling for invalid paths and empty folders
  - _Requirements: 1.1, 1.2, 1.3, 1.4, 1.5_

- [ ]* 3.1 Write property test for path validation
  - **Property 1: Path validation correctness**
  - **Validates: Requirements 1.1, 1.2**

- [ ]* 3.2 Write property test for image identification
  - **Property 2: Image file identification**
  - **Validates: Requirements 1.4**

- [ ]* 3.3 Write property test for alphabetical ordering
  - **Property 3: Alphabetical processing order**
  - **Validates: Requirements 1.5**


- [x] 4. Implement OCR processor module








  - Write preprocess_image function with grayscale conversion, thresholding, and denoising
  - Write extract_text_from_image function using pytesseract
  - Configure Tesseract with appropriate PSM and OEM settings
  - Add error handling for corrupted images and OCR failures
  - Implement timeout mechanism (30 seconds per image)
  - _Requirements: 2.1, 2.2, 2.3, 2.4, 2.5_

- [ ]* 4.1 Write property test for OCR resilience
  - **Property 4: OCR failure resilience**
  - **Validates: Requirements 2.2, 7.1, 7.4**

- [ ]* 4.2 Write unit tests for OCR processor
  - Test text extraction with sample images
  - Test error handling with corrupted images
  - Test preprocessing functions

- [x] 5. Implement pattern analyzer module





  - Write extract_urls function with comprehensive URL regex pattern
  - Write extract_dois function with DOI pattern matching
  - Write extract_references function for citation detection (author-year, numbered, bibliographic)
  - Write helper function to extract ISBN numbers
  - Add URL validation to ensure extracted URLs are syntactically valid
  - _Requirements: 3.1, 3.2, 3.3, 3.4, 3.5, 4.1, 4.2, 4.3, 4.4, 4.5_

- [ ]* 5.1 Write property test for URL extraction
  - **Property 6: URL extraction completeness**
  - **Validates: Requirements 3.1, 3.2, 3.5**

- [ ]* 5.2 Write property test for duplicate URL preservation
  - **Property 7: Duplicate URL preservation**
  - **Validates: Requirements 3.4**

- [ ]* 5.3 Write property test for reference extraction
  - **Property 8: Reference extraction comprehensiveness**
  - **Validates: Requirements 4.1, 4.2, 4.3**

- [ ]* 5.4 Write property test for identifier extraction
  - **Property 9: Identifier extraction accuracy**
  - **Validates: Requirements 4.4, 4.5**

- [ ]* 5.5 Write unit tests for pattern analyzer
  - Test URL extraction with various URL formats
  - Test reference extraction with different citation styles
  - Test DOI and ISBN extraction

- [x] 6. Implement markdown generator module



  - Write format_image_section function to create markdown for single image results
  - Write function to format URLs as clickable markdown links
  - Write function to generate summary section with statistics
  - Write generate_markdown function to create complete output file
  - Ensure proper markdown syntax for headers, lists, and links
  - Add timestamp-based filename generation
  - _Requirements: 5.1, 5.2, 5.3, 5.4, 5.5, 6.1, 6.2, 6.3, 6.4, 6.5_

- [ ]* 6.1 Write property test for output file generation
  - **Property 10: Output file generation**
  - **Validates: Requirements 5.1, 5.2**

- [ ]* 6.2 Write property test for content organization
  - **Property 11: Content organization by source**
  - **Validates: Requirements 5.3, 5.4, 6.2, 6.3**

- [ ]* 6.3 Write property test for markdown syntax validity
  - **Property 12: Markdown syntax validity**
  - **Validates: Requirements 6.1, 6.4**

- [ ]* 6.4 Write property test for summary accuracy
  - **Property 13: Summary accuracy**
  - **Validates: Requirements 6.5, 7.5**

- [ ]* 6.5 Write unit tests for markdown generator
  - Test markdown formatting functions
  - Test section generation
  - Test summary generation

- [x] 7. Implement main controller and orchestration





  - Write main function to orchestrate the complete workflow
  - Implement progress reporting for each processing stage
  - Add display of total images at start
  - Add per-image progress output with items found
  - Add final summary output with file location and processing time
  - Integrate all modules (discovery, OCR, analysis, generation)
  - _Requirements: 8.1, 8.2, 8.3, 8.4, 8.5_

- [ ]* 7.1 Write property test for progress reporting
  - **Property 15: Progress reporting completeness**
  - **Validates: Requirements 8.2, 8.3**

- [x] 8. Implement comprehensive error handling





  - Add error handling for file write failures
  - Implement error logging to console and results
  - Add error summary to markdown output
  - Ensure processing continues after individual image failures
  - Add appropriate exit codes for different error types
  - _Requirements: 7.1, 7.2, 7.3, 7.4, 7.5_

- [ ]* 8.1 Write property test for error recovery
  - **Property 14: Error recovery and reporting**
  - **Validates: Requirements 7.2, 7.3**

- [ ]* 8.2 Write integration tests for error handling
  - Test complete pipeline with mixed valid/invalid images
  - Test error recovery scenarios
  - Test error reporting in output


- [x] 9. Add command-line interface




  - Implement argument parser for folder path input
  - Add help text and usage examples
  - Add optional arguments for output filename customization
  - Add version information
  - _Requirements: 1.1_

- [x] 10. Create sample test data





  - Create test_images directory with sample workshop photos
  - Include images with URLs, references, and citations
  - Include edge cases (empty images, corrupted files)
  - Document expected outputs for test images
  - _Requirements: All_

- [ ]* 11. Write end-to-end integration tests
  - Test complete processing pipeline with sample images
  - Verify output file generation and content
  - Test with various folder configurations
  - _Requirements: All_

- [x] 12. Add documentation




  - Write README.md with installation instructions
  - Document Tesseract installation requirements
  - Add usage examples and command-line options
  - Document supported image formats and limitations
  - _Requirements: All_

- [x] 13. Final checkpoint - Ensure all tests pass





  - Ensure all tests pass, ask the user if questions arise.
