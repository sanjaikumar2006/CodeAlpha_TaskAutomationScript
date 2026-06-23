"""
Task 3: Task Automation with Python Scripts
Demo script showing all three automation options
"""

import os
import sys

def print_header(option_num, title):
    print(f"\n{'='*60}")
    print(f"Option {option_num}: {title}")
    print(f"{'='*60}\n")

def demo_option1():
    """Demo: Move JPG files"""
    print_header(1, "Move JPG Files")
    
    # Create sample directories and files
    from pathlib import Path
    
    source = Path("sample_images")
    dest = Path("organized_images")
    
    source.mkdir(exist_ok=True)
    dest.mkdir(exist_ok=True)
    
    # Create sample jpg files
    for i in range(3):
        (source / f"photo_{i+1}.jpg").touch()
    
    print(f"Created sample .jpg files in '{source}'")
    
    # Import and run
    from option1_jpg_mover.move_jpg_files import move_jpg_files
    move_jpg_files(str(source), str(dest))

def demo_option2():
    """Demo: Extract Emails"""
    print_header(2, "Extract Email Addresses")
    
    from pathlib import Path
    
    # Create sample text file with emails
    sample_file = Path("sample_text.txt")
    
    sample_content = """
    Contact information:
    For support, email us at: support@example.com
    Sales team: sales@company.org
    My personal email is john.doe@email.com
    You can reach us at: contact@example.com
    Another contact: sarah.smith@domain.co.uk
    """
    
    sample_file.write_text(sample_content)
    print(f"Created sample text file: {sample_file}")
    
    # Import and run
    from option2_email_extractor.extract_emails import extract_emails
    extract_emails(str(sample_file), "extracted_emails.txt")

def demo_option3():
    """Demo: Scrape Webpage Title"""
    print_header(3, "Scrape Webpage Title")
    
    try:
        # Check if requests is installed
        import requests
        
        # Import and run
        from option3_web_scraper.scrape_title import scrape_webpage_title
        scrape_webpage_title("https://www.python.org", "webpage_title.txt")
        
    except ImportError:
        print("✗ Error: 'requests' library not installed")
        print("Install it with: pip install requests")

def main():
    print("\n" + "="*60)
    print("TASK 3: TASK AUTOMATION WITH PYTHON SCRIPTS")
    print("="*60)
    
    print("\nThis demo will show all three automation options:")
    print("1. Move JPG files")
    print("2. Extract emails")
    print("3. Scrape webpage title")
    
    try:
        demo_option1()
    except Exception as e:
        print(f"✗ Option 1 failed: {e}")
    
    try:
        demo_option2()
    except Exception as e:
        print(f"✗ Option 2 failed: {e}")
    
    try:
        demo_option3()
    except Exception as e:
        print(f"✗ Option 3 failed: {e}")
    
    print(f"\n{'='*60}")
    print("Demo completed! Check the generated files:")
    print("- organized_images/ (Option 1)")
    print("- extracted_emails.txt (Option 2)")
    print("- webpage_title.txt (Option 3)")
    print(f"{'='*60}\n")

if __name__ == "__main__":
    main()
