"""
Option 3: Scrape the title of a fixed webpage and save it
Uses: requests, file handling
Note: Requires 'requests' library - install with: pip install requests
"""

import requests
import os
from datetime import datetime

def scrape_webpage_title(url, output_file):
    """
    Scrape the title of a webpage and save it with metadata
    """
    try:
        # Fetch the webpage
        print(f"📡 Fetching: {url}")
        response = requests.get(url, timeout=10)
        response.raise_for_status()
        
        # Extract title from HTML
        html_content = response.text
        
        # Simple title extraction (look for <title> tag)
        import re
        title_match = re.search(r'<title[^>]*>([^<]+)</title>', html_content, re.IGNORECASE)
        
        if title_match:
            title = title_match.group(1).strip()
        else:
            title = "No title found"
        
        # Save to file with metadata
        timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        
        with open(output_file, 'w', encoding='utf-8') as f:
            f.write(f"URL: {url}\n")
            f.write(f"Scraped: {timestamp}\n")
            f.write(f"Status Code: {response.status_code}\n")
            f.write(f"{'='*50}\n")
            f.write(f"Title: {title}\n")
        
        print(f"✓ Title extracted: {title}")
        print(f"✓ Saved to: {output_file}")
        
    except requests.exceptions.RequestException as e:
        print(f"✗ Error fetching URL: {e}")
    except Exception as e:
        print(f"✗ Error: {e}")

if __name__ == "__main__":
    # Configure these
    WEBPAGE_URL = "https://www.google.com"  # URL to scrape
    OUTPUT_FILE = "webpage_title.txt"  # Where to save the result
    
    # Run the function
    scrape_webpage_title(WEBPAGE_URL, OUTPUT_FILE)
