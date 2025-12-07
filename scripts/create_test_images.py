"""
Script to generate sample test images for the Workshop Image Processor.
This creates test images with various content types for testing.
"""

from PIL import Image, ImageDraw, ImageFont
import os

def create_test_images_directory():
    """Create test_images directory if it doesn't exist."""
    os.makedirs('test_images', exist_ok=True)
    print("Created test_images directory")

def create_image_with_text(filename, text_lines, size=(800, 600), bg_color='white', text_color='black'):
    """
    Create an image with text content.
    
    Args:
        filename: Output filename
        text_lines: List of text lines to draw
        size: Image size (width, height)
        bg_color: Background color
        text_color: Text color
    """
    img = Image.new('RGB', size, color=bg_color)
    draw = ImageDraw.Draw(img)
    
    # Try to use a default font, fall back to default if not available
    try:
        font = ImageFont.truetype("arial.ttf", 24)
    except:
        font = ImageFont.load_default()
    
    y_position = 50
    for line in text_lines:
        draw.text((50, y_position), line, fill=text_color, font=font)
        y_position += 40
    
    filepath = os.path.join('test_images', filename)
    img.save(filepath)
    print(f"Created {filepath}")

def create_corrupted_image(filename):
    """Create a corrupted image file for error testing."""
    filepath = os.path.join('test_images', filename)
    with open(filepath, 'wb') as f:
        f.write(b'This is not a valid image file\x00\x01\x02\x03')
    print(f"Created corrupted file {filepath}")

def create_empty_image(filename, size=(800, 600)):
    """Create an empty white image with no text."""
    img = Image.new('RGB', size, color='white')
    filepath = os.path.join('test_images', filename)
    img.save(filepath)
    print(f"Created empty image {filepath}")

def main():
    """Generate all test images."""
    create_test_images_directory()
    
    # Test image 1: URLs with various schemes
    create_image_with_text(
        '01_urls_http_https.jpg',
        [
            'Workshop Resources',
            '',
            'https://github.com/workshop/materials',
            'http://example.com/slides',
            'https://docs.python.org/3/library/',
            'www.conference2024.org',
        ]
    )
    
    # Test image 2: Academic references with author-year format
    create_image_with_text(
        '02_references_author_year.jpg',
        [
            'Key References',
            '',
            'Smith et al., 2024. Machine Learning Fundamentals',
            'Johnson and Lee, 2023. Data Science Applications',
            '(Brown et al., 2022)',
            'Wilson, 2021. "Deep Learning Techniques"',
        ]
    )
    
    # Test image 3: DOI identifiers
    create_image_with_text(
        '03_dois.jpg',
        [
            'Published Papers',
            '',
            'DOI: 10.1234/example.2024.001',
            'doi:10.5678/journal.2023.456',
            '10.9012/conference.2022.789',
        ]
    )
    
    # Test image 4: ISBN numbers
    create_image_with_text(
        '04_isbn.jpg',
        [
            'Recommended Books',
            '',
            'ISBN: 978-0-123456-78-9',
            'ISBN-13: 978-1-234567-89-0',
            'ISBN 0-12-345678-X',
        ]
    )
    
    # Test image 5: Mixed content (URLs + references)
    create_image_with_text(
        '05_mixed_content.jpg',
        [
            'Additional Resources',
            '',
            'https://arxiv.org/abs/2024.12345',
            'Garcia et al., 2024. Neural Networks',
            'ftp://files.example.com/data',
            '[1] Thompson, A. (2023). AI Research',
        ]
    )
    
    # Test image 6: Numbered references
    create_image_with_text(
        '06_numbered_references.jpg',
        [
            'Bibliography',
            '',
            '[1] Anderson, 2024. Computer Vision',
            '[2] Martinez, 2023. Pattern Recognition',
            '[10] Chen et al., 2022. Image Processing',
        ]
    )
    
    # Test image 7: Duplicate URLs (for testing duplicate preservation)
    create_image_with_text(
        '07_duplicate_urls.jpg',
        [
            'Important Links',
            '',
            'https://github.com/workshop/materials',
            'https://example.com/resource',
            'https://github.com/workshop/materials',
        ]
    )
    
    # Test image 8: Empty image (no text)
    create_empty_image('08_empty_no_text.jpg')
    
    # Test image 9: Complex URLs with parameters
    create_image_with_text(
        '09_complex_urls.jpg',
        [
            'Advanced Resources',
            '',
            'https://api.example.com/v1/data?key=abc123',
            'https://site.com/path/to/resource#section',
            'www.example.org/page?param=value&other=123',
        ]
    )
    
    # Test image 10: Mixed citation formats
    create_image_with_text(
        '10_mixed_citations.jpg',
        [
            'References',
            '',
            'Lee, 2024. "Title of Paper"',
            'DOI: 10.1111/test.2024',
            'ISBN: 978-0-987654-32-1',
            '(Kumar et al., 2023)',
        ]
    )
    
    # Test image 11: Corrupted file
    create_corrupted_image('11_corrupted.jpg')
    
    # Test image 12: Very long URL
    create_image_with_text(
        '12_long_url.jpg',
        [
            'Long URL Test',
            '',
            'https://example.com/very/long/path/to/resource/with/many/segments',
        ]
    )
    
    # Test image 13: Special characters in text
    create_image_with_text(
        '13_special_chars.jpg',
        [
            'Special Characters',
            '',
            'https://example.com/path?query=test&value=100%',
            'Author & Co-Author, 2024',
            'Title: "Testing (Special) Characters"',
        ]
    )
    
    # Test image 14: FTP URLs
    create_image_with_text(
        '14_ftp_urls.jpg',
        [
            'FTP Resources',
            '',
            'ftp://ftp.example.com/pub/data',
            'ftp://files.server.org/downloads',
        ]
    )
    
    # Test image 15: No URLs or references (just regular text)
    create_image_with_text(
        '15_no_patterns.jpg',
        [
            'Workshop Schedule',
            '',
            'Morning Session: 9:00 AM - 12:00 PM',
            'Lunch Break: 12:00 PM - 1:00 PM',
            'Afternoon Session: 1:00 PM - 4:00 PM',
        ]
    )
    
    print("\nAll test images created successfully!")
    print("Test images are located in the 'test_images' directory")

if __name__ == '__main__':
    main()
