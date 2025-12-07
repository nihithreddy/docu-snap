# Requirements Document

## Introduction

This document specifies the requirements for DocuSnap, a system that automates the extraction of URLs, references, and citations from presentation photographs. DocuSnap documents information from snapshots quickly and accurately. The system processes images from a specified folder and generates a consolidated markdown file containing all discovered information, eliminating the manual effort of transcribing URLs and references from multiple photos.

## Glossary

- **DocuSnap**: The Python-based system that processes presentation photographs to extract textual information
- **OCR Engine**: Optical Character Recognition component that converts image text to machine-readable text
- **URL**: Uniform Resource Locator - web addresses found in presentation slides
- **Reference**: Academic or professional citations, bibliographic entries, or source attributions
- **Citation**: Formal reference to published or unpublished sources
- **Output File**: The generated markdown file containing extracted information
- **Source Image**: A photograph taken during a workshop containing presentation content

## Requirements

### Requirement 1

**User Story:** As a workshop attendee, I want to provide a folder path containing my workshop photos, so that the system can process all images in that location.

#### Acceptance Criteria

1. WHEN a user provides a folder path THEN the DocuSnap SHALL validate that the path exists and is accessible
2. WHEN the folder path is invalid or inaccessible THEN the DocuSnap SHALL report a clear error message and terminate gracefully
3. WHEN the folder contains no image files THEN the DocuSnap SHALL notify the user and terminate without creating an output file
4. WHEN the folder contains image files THEN the DocuSnap SHALL identify all supported image formats (JPEG, PNG, JPG, HEIC)
5. THE DocuSnap SHALL process images in a consistent order (alphabetically by filename)

### Requirement 2

**User Story:** As a workshop attendee, I want the system to extract text from each photograph using OCR, so that URLs and references can be identified.

#### Acceptance Criteria

1. WHEN processing a source image THEN the DocuSnap SHALL apply OCR to extract all visible text
2. WHEN OCR processing fails for an image THEN the DocuSnap SHALL log the failure and continue processing remaining images
3. WHEN an image contains no readable text THEN the DocuSnap SHALL skip that image and continue processing
4. WHEN text is extracted THEN the DocuSnap SHALL preserve the text for pattern matching analysis
5. THE DocuSnap SHALL handle images with varying quality, orientation, and lighting conditions

### Requirement 3

**User Story:** As a workshop attendee, I want the system to identify URLs in the extracted text, so that I can easily access web resources mentioned in presentations.

#### Acceptance Criteria

1. WHEN extracted text contains URL patterns THEN the DocuSnap SHALL identify and capture complete URLs
2. THE DocuSnap SHALL recognize URLs with common schemes (http, https, ftp, www)
3. WHEN a URL spans multiple lines in the image THEN the DocuSnap SHALL attempt to reconstruct the complete URL
4. WHEN duplicate URLs are found across multiple images THEN the DocuSnap SHALL include each occurrence with its source image reference
5. THE DocuSnap SHALL validate that extracted URLs conform to valid URL syntax

### Requirement 4

**User Story:** As a workshop attendee, I want the system to identify references and citations in the extracted text, so that I can follow up on academic or professional sources.

#### Acceptance Criteria

1. WHEN extracted text contains citation patterns THEN the DocuSnap SHALL identify and capture references
2. THE DocuSnap SHALL recognize common citation formats (author-year, numbered references, DOI patterns)
3. WHEN text contains bibliographic information THEN the DocuSnap SHALL extract author names, publication years, and titles
4. WHEN text contains DOI identifiers THEN the DocuSnap SHALL capture the complete DOI string
5. THE DocuSnap SHALL identify ISBN numbers when present in the extracted text

### Requirement 5

**User Story:** As a workshop attendee, I want all extracted information consolidated into a single markdown file, so that I have one organized document to reference.

#### Acceptance Criteria

1. WHEN processing completes THEN the DocuSnap SHALL generate a markdown file in the source folder
2. THE DocuSnap SHALL name the output file with a timestamp to prevent overwriting previous extractions
3. WHEN writing the output file THEN the DocuSnap SHALL organize content by source image
4. WHEN writing the output file THEN the DocuSnap SHALL include clear section headers for each source image
5. WHEN no URLs or references are found in any image THEN the DocuSnap SHALL create an output file indicating no information was extracted

### Requirement 6

**User Story:** As a workshop attendee, I want the markdown file to be well-formatted and readable, so that I can easily navigate and use the extracted information.

#### Acceptance Criteria

1. WHEN generating the output file THEN the DocuSnap SHALL format URLs as clickable markdown links
2. WHEN generating the output file THEN the DocuSnap SHALL group URLs separately from references for each image
3. WHEN generating the output file THEN the DocuSnap SHALL include the source image filename for each section
4. WHEN generating the output file THEN the DocuSnap SHALL use proper markdown syntax for headers, lists, and links
5. THE DocuSnap SHALL include a summary section at the beginning showing total images processed and total items found

### Requirement 7

**User Story:** As a workshop attendee, I want the system to handle errors gracefully, so that processing continues even if individual images fail.

#### Acceptance Criteria

1. WHEN an image file is corrupted or unreadable THEN the DocuSnap SHALL log the error and continue with remaining images
2. WHEN OCR processing fails THEN the DocuSnap SHALL record the failure in the output file and continue processing
3. WHEN file write operations fail THEN the DocuSnap SHALL report the error with specific details
4. THE DocuSnap SHALL complete processing of all valid images even when some images fail
5. WHEN processing completes THEN the DocuSnap SHALL provide a summary of successful and failed operations

### Requirement 8

**User Story:** As a workshop attendee, I want the system to provide progress feedback during processing, so that I know the system is working on large image sets.

#### Acceptance Criteria

1. WHEN processing begins THEN the DocuSnap SHALL display the total number of images to be processed
2. WHILE processing images THEN the DocuSnap SHALL display progress for each image being processed
3. WHEN each image completes THEN the DocuSnap SHALL indicate completion and show items found
4. WHEN processing completes THEN the DocuSnap SHALL display the output file location
5. THE DocuSnap SHALL display processing time upon completion
