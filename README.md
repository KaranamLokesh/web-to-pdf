# Web to PDF Converter

A simple Python tool to convert web pages to print-friendly PDFs.

## Features

- Convert web pages to PDF with print-friendly formatting
- Support for multiple URLs
- Automatic filename generation from URLs
- Organized PDF storage in a separate folder

## Installation

1. Install Python dependencies:
```bash
pip install -e .
```

2. Install Playwright browsers:
```bash
playwright install chromium
```

## Usage

### Method 1: Using URLs file

1. Add URLs to `urls.txt` (one URL per line)
2. Run the script:
```bash
python web_to_pdf.py
```

### Method 2: Command line arguments

```bash
python web_to_pdf.py https://example.com https://www.example.org/page
```

## Output

All PDFs are saved in the `pdfs/` folder with automatically generated filenames based on the URL.

## Requirements

- Python 3.8+
- Playwright (installed automatically with dependencies)

