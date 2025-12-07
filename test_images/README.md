# Test Images Directory

This directory contains 15 sample test images for the Workshop Image Processor.

## Quick Reference

| Image | Content Type | Purpose |
|-------|-------------|---------|
| 01_urls_http_https.jpg | HTTP/HTTPS/WWW URLs | Test URL extraction with various schemes |
| 02_references_author_year.jpg | Author-year citations | Test author-year format extraction |
| 03_dois.jpg | DOI identifiers | Test DOI pattern matching |
| 04_isbn.jpg | ISBN numbers | Test ISBN extraction |
| 05_mixed_content.jpg | URLs + References | Test mixed content handling |
| 06_numbered_references.jpg | Numbered citations | Test numbered reference format |
| 07_duplicate_urls.jpg | Duplicate URLs | Test duplicate preservation |
| 08_empty_no_text.jpg | Empty image | Test empty image handling |
| 09_complex_urls.jpg | URLs with parameters | Test complex URL extraction |
| 10_mixed_citations.jpg | Multiple formats | Test mixed citation formats |
| 11_corrupted.jpg | Invalid file | Test error handling |
| 12_long_url.jpg | Long URL | Test long URL handling |
| 13_special_chars.jpg | Special characters | Test special character handling |
| 14_ftp_urls.jpg | FTP URLs | Test FTP scheme recognition |
| 15_no_patterns.jpg | Regular text | Test text without patterns |

## Usage

To test the Workshop Image Processor with these images:

```bash
python main.py test_images
```

## Expected Results

- **Total Images**: 15
- **Successful**: 14
- **Failed**: 1 (11_corrupted.jpg)
- **Total URLs**: ~15-20
- **Total References**: ~10-15
- **Total DOIs**: ~4

See `../TEST_DATA_DOCUMENTATION.md` for detailed expected outputs for each image.

## Regenerating Test Images

If you need to regenerate these test images:

```bash
python create_test_images.py
```

This will recreate all test images with the same content.
