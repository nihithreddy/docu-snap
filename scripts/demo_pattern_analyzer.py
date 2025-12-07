"""
Demonstration of Pattern Analyzer Module
Shows extraction of URLs, DOIs, references, and ISBNs from sample text
"""

from pattern_analyzer import extract_urls, extract_dois, extract_references


def demo():
    """Demonstrate pattern analyzer with realistic workshop slide text."""
    
    # Sample text that might appear in workshop presentation slides
    sample_text = """
    Machine Learning Resources
    
    For more information, visit:
    - https://scikit-learn.org/stable/
    - www.tensorflow.org
    - http://pytorch.org/tutorials
    
    Key References:
    Smith et al., 2024. "Deep Learning Applications in Computer Vision"
    Johnson (2023). Neural Network Fundamentals
    [1] Brown, A. & Davis, B. (2022). Introduction to AI.
    
    DOI: 10.1234/ml.2024.001
    DOI: 10.5678/cv.2023.042
    
    Recommended Books:
    ISBN: 978-0-123456-78-9
    ISBN 0-987-65432-1
    
    Additional resources at ftp://downloads.example.com/datasets
    """
    
    print("="*70)
    print("PATTERN ANALYZER DEMONSTRATION")
    print("="*70)
    
    print("\n📄 SAMPLE TEXT:")
    print("-"*70)
    print(sample_text)
    
    print("\n🔗 EXTRACTED URLs:")
    print("-"*70)
    urls = extract_urls(sample_text)
    for i, url in enumerate(urls, 1):
        print(f"  {i}. {url}")
    print(f"\n  Total URLs found: {len(urls)}")
    
    print("\n📚 EXTRACTED DOIs:")
    print("-"*70)
    dois = extract_dois(sample_text)
    for i, doi in enumerate(dois, 1):
        print(f"  {i}. {doi}")
    print(f"\n  Total DOIs found: {len(dois)}")
    
    print("\n📖 EXTRACTED REFERENCES:")
    print("-"*70)
    references = extract_references(sample_text)
    for i, ref in enumerate(references, 1):
        print(f"  {i}. {ref}")
    print(f"\n  Total references found: {len(references)}")
    
    print("\n" + "="*70)
    print("✓ Pattern analysis complete!")
    print("="*70)


if __name__ == "__main__":
    demo()
