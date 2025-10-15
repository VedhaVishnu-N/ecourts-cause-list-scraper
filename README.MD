# District Court Cause List Scraper

Python tool to scrape daily cause lists from Indian district courts and save them as **PDF** and **JSON** files.

---

## Features

- Generate cause list URL from district name automatically.
- Extract headings and tables from the cause list page.
- Save structured data as **JSON** for automation.
- Save a readable **PDF** copy.
- Handles manual CAPTCHA when required.

---

## Requirements

- Python 3.12+
- Libraries: `selenium`, `beautifulsoup4`, `webdriver-manager`, `reportlab`, `fpdf`

Install dependencies:

```bash
pip install selenium beautifulsoup4 webdriver-manager reportlab fpdf

Usage
python main.py


Enter district court name when prompted.

Complete CAPTCHA in browser (if prompted).

Cause list will be extracted and saved in downloads/.

Output example:

downloads/
├─ Tiruppur_district_court_YYYY-MM-DD.pdf
├─ Tiruppur_district_court_YYYY-MM-DD.json

Project Structure
project/
├─ main.py          # Entry point
├─ driver_utils.py  # Selenium driver setup
├─ parser.py        # HTML parsing
├─ output.py        # PDF & JSON generation
├─ downloads/       # Saved files

**Implementation Note:**  
This project leverages Python scripting with Selenium and BeautifulSoup to automate data extraction from district court cause lists. Some portions of the initial code structure and helper functions were inspired by AI-assisted development to speed up implementation, and then customized and tested for accuracy.

Notes

Works with district courts following standard URL naming.

CAPTCHA must be solved manually.

Suitable for automation and reporting purposes.