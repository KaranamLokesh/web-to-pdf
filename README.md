# Web to PDF Converter

A simple Python tool to convert web pages to print-friendly PDFs.

## Features

- Convert web pages to PDF with print-friendly formatting
- Support for multiple URLs
- Automatic filename generation from URLs
- Organized PDF storage in a separate folder

## Installation

Follow these steps to set up the project locally.

### 1) Create and activate a virtual environment

macOS/Linux:
```bash
python3 -m venv venv
source venv/bin/activate
```

Windows (PowerShell):
```powershell
python -m venv venv
venv\Scripts\Activate.ps1
```

### 2) Install project dependencies
Editable install (recommended for local development):
```bash
python -m pip install -e .
```

If your system shows a “externally-managed-environment” (PEP 668) error, ensure you are inside the virtual environment created in step 1. Do not install system-wide.

### 3) Install Playwright browsers
At least Chromium is required:
```bash
playwright install chromium
```

Optionally install all supported browsers:
```bash
playwright install
```

### 4) Verify the setup
Run a quick conversion test (this downloads the target page and produces a PDF in `pdfs/`):
```bash
python web_to_pdf.py https://example.com
```
You should see an `example.com.pdf` file in the `pdfs/` directory.

### 5) Troubleshooting
- If Python cannot find Playwright, ensure your virtual environment is activated (`source venv/bin/activate`) before running commands.
- If browser downloads are blocked, re-run: `playwright install chromium`
- On CI or headless servers, no extra flags are necessary; Chromium is launched in headless mode by default.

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

