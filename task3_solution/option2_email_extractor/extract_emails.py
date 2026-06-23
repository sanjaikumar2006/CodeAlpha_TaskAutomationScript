"""
Option 2: Extract all email addresses from a .txt file and save them to another file
Uses: re (regular expressions), file handling
"""

import re
import os

def extract_emails(input_file, output_file):
    """
    Extract all email addresses from input_file and save to output_file
    Uses regex pattern to match email addresses
    """
    try:
        # Check if input file exists
        if not os.path.exists(input_file):
            print(f"✗ Error: {input_file} not found")
            return
        
        # Read the input file
        with open(input_file, 'r', encoding='utf-8') as f:
            content = f.read()
        
        # Regex pattern for email addresses
        email_pattern = r'[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}'
        emails = re.findall(email_pattern, content)
        
        # Remove duplicates and sort
        unique_emails = sorted(set(emails))
        
        # Write to output file
        with open(output_file, 'w', encoding='utf-8') as f:
            for email in unique_emails:
                f.write(email + '\n')
        
        print(f"✓ Successfully extracted {len(unique_emails)} unique email(s)")
        print(f"✓ Emails saved to: {output_file}")
        print("\nExtracted emails:")
        for email in unique_emails:
            print(f"  - {email}")
        
    except Exception as e:
        print(f"✗ Error: {e}")

if __name__ == "__main__":
    # Configure these file paths
    INPUT_FILE = "text_with_emails.txt"  # File containing emails
    OUTPUT_FILE = "extracted_emails.txt"  # Where to save emails
    
    # Run the function
    extract_emails(INPUT_FILE, OUTPUT_FILE)
