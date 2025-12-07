"""
Markdown Generator Module

Creates formatted markdown output file with extracted URLs, references, and citations
organized by source image with proper markdown syntax.
"""

import logging
from pathlib import Path
from datetime import datetime
from typing import List
from .data_models import ImageResult, ProcessingResults


logger = logging.getLogger(__name__)


def format_image_section(image_result: ImageResult) -> str:
    """
    Formats results from a single image as markdown section.
    
    Args:
        image_result: Results from processing one image
        
    Returns:
        Formatted markdown string for this image's section
    """
    lines = []
    
    # Section header with image filename
    lines.append(f"## Image: {image_result.image_path.name}")
    lines.append("")
    
    # Check if processing was successful
    if not image_result.success:
        lines.append(f"**Error**: {image_result.error_message}")
        lines.append("")
        return "\n".join(lines)
    
    # Check if any items were found
    has_content = bool(image_result.urls or image_result.references or image_result.dois)
    
    if not has_content:
        lines.append("*No URLs or references found in this image.*")
        lines.append("")
        return "\n".join(lines)
    
    # URLs section
    if image_result.urls:
        lines.append("### URLs")
        for url in image_result.urls:
            # Format as clickable markdown link
            lines.append(f"- [{url}]({url})")
        lines.append("")
    
    # References section (includes DOIs and other references)
    if image_result.references or image_result.dois:
        lines.append("### References")
        
        # Add DOIs first (if not already in references)
        for doi in image_result.dois:
            doi_ref = f"DOI: {doi}"
            if doi_ref not in image_result.references:
                lines.append(f"- {doi_ref}")
        
        # Add other references
        for ref in image_result.references:
            lines.append(f"- {ref}")
        lines.append("")
    
    return "\n".join(lines)


def _format_summary_section(results: ProcessingResults) -> str:
    """
    Formats the summary section at the beginning of the markdown file.
    
    Args:
        results: Overall processing results
        
    Returns:
        Formatted markdown string for summary section
    """
    lines = []
    
    lines.append("# Workshop Image Processing Results")
    lines.append("")
    lines.append(f"**Generated**: {results.timestamp.strftime('%Y-%m-%d %H:%M:%S')}")
    lines.append(f"**Total Images Processed**: {results.total_images}")
    lines.append(f"**Successful**: {results.successful_images}")
    lines.append(f"**Failed**: {results.failed_images}")
    lines.append(f"**Total URLs Found**: {results.total_urls}")
    lines.append(f"**Total References Found**: {results.total_references}")
    lines.append("")
    lines.append("---")
    lines.append("")
    
    return "\n".join(lines)


def _format_error_section(results: ProcessingResults) -> str:
    """
    Formats the error section listing all failed images with detailed error information.
    
    Args:
        results: Overall processing results
        
    Returns:
        Formatted markdown string for error section, or empty string if no errors
    """
    failed_results = [r for r in results.image_results if not r.success]
    
    if not failed_results:
        return ""
    
    lines = []
    lines.append("## Processing Errors")
    lines.append("")
    lines.append(f"**Total Failed Images**: {len(failed_results)} of {results.total_images}")
    lines.append("")
    
    # Group errors by type for better organization
    error_groups = {}
    for result in failed_results:
        error_type = result.error_message.split(':')[0] if ':' in result.error_message else result.error_message
        if error_type not in error_groups:
            error_groups[error_type] = []
        error_groups[error_type].append(result)
    
    # Display errors grouped by type
    for error_type, results_list in error_groups.items():
        lines.append(f"### {error_type}")
        lines.append("")
        for result in results_list:
            lines.append(f"- **{result.image_path.name}**")
            lines.append(f"  - Error: {result.error_message}")
            lines.append(f"  - Processing time: {result.processing_time:.2f}s")
        lines.append("")
    
    lines.append("---")
    lines.append("")
    
    return "\n".join(lines)


def generate_markdown(results: ProcessingResults, output_path: Path) -> None:
    """
    Generates markdown file from processing results.
    
    Creates a well-formatted markdown file with:
    - Summary section with statistics
    - Individual sections for each processed image
    - URLs formatted as clickable links
    - References grouped separately from URLs
    - Error section for failed images
    - Processing time footer
    
    Args:
        results: Consolidated processing results
        output_path: Path where markdown file should be written
        
    Raises:
        IOError: If file cannot be written
    """
    try:
        logger.info(f"Generating markdown output: {output_path}")
        
        content_parts = []
        
        # Add summary section
        content_parts.append(_format_summary_section(results))
        
        # Add section for each image
        for image_result in results.image_results:
            content_parts.append(format_image_section(image_result))
            content_parts.append("---")
            content_parts.append("")
        
        # Add error section if there were failures
        error_section = _format_error_section(results)
        if error_section:
            content_parts.append(error_section)
        
        # Add footer with processing time
        content_parts.append(f"**Total Processing Time**: {results.total_processing_time:.1f} seconds")
        content_parts.append("")
        
        # Combine all parts
        full_content = "\n".join(content_parts)
        
        # Write to file
        output_path.write_text(full_content, encoding='utf-8')
        
        logger.info(f"Successfully generated markdown file: {output_path}")
        
    except Exception as e:
        logger.error(f"Failed to write markdown file: {e}")
        raise IOError(f"Failed to write output file {output_path}: {e}")
