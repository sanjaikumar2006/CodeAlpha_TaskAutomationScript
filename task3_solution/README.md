# Task 3: Task Automation with Python Scripts

## Overview
This project demonstrates three different automation tasks using Python.

## Project Structure
```
task3_solution/
├── option1_jpg_mover/
│   └── move_jpg_files.py
├── option2_email_extractor/
│   └── extract_emails.py
├── option3_web_scraper/
│   └── scrape_title.py
├── README.md
└── main.py (demo all options)
```

## Options

### Option 1: Move JPG Files 📷
**File:** `option1_jpg_mover/move_jpg_files.py`

**Purpose:** Automatically move all .jpg files from one folder to another

**Key Concepts:** `os`, `shutil`

**How to use:**
```python
from option1_jpg_mover.move_jpg_files import move_jpg_files

move_jpg_files("source_folder", "destination_folder")
```

**Setup:** Create test images in a folder named "images"

---

### Option 2: Extract Emails 📧
**File:** `option2_email_extractor/extract_emails.py`

**Purpose:** Extract all email addresses from a text file

**Key Concepts:** `re` (regex), file handling

**How to use:**
```python
from option2_email_extractor.extract_emails import extract_emails

extract_emails("input.txt", "output.txt")
```

**Setup:** Create a text file with email addresses

---

### Option 3: Scrape Webpage Title 🌐
**File:** `option3_web_scraper/scrape_title.py`

**Purpose:** Scrape and save the title of a webpage

**Key Concepts:** `requests`, file handling

**Requirements:** 
```bash
pip install requests
```

**How to use:**
```python
from option3_web_scraper.scrape_title import scrape_webpage_title

scrape_webpage_title("https://example.com", "output.txt")
```

---

## Running the Examples

### Run Individual Options:
```bash
# Option 1
python option1_jpg_mover/move_jpg_files.py

# Option 2
python option2_email_extractor/extract_emails.py

# Option 3
python option3_web_scraper/scrape_title.py
```

### Run Demo:
```bash
python main.py
```

## Error Handling
All scripts include error handling for:
- Missing files
- Invalid paths
- Network errors (for web scraper)
- File encoding issues

## Notes
- All scripts use `print()` statements for user feedback
- Duplicate handling is implemented where needed
- Safe to run multiple times (no data loss)
