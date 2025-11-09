#!/usr/bin/env python3
"""
Web to PDF converter - converts web pages to print-friendly PDFs.
"""

import sys
from pathlib import Path
from typing import List
from urllib.parse import urlparse

from playwright.sync_api import sync_playwright


def sanitize_filename(url: str) -> str:
    """Convert URL to a safe filename."""
    parsed = urlparse(url)
    domain = parsed.netloc.replace("www.", "")
    path = parsed.path.strip("/").replace("/", "_")
    if not path:
        path = "index"
    filename = f"{domain}_{path}" if path != "index" else domain
    # Remove invalid filename characters
    invalid_chars = '<>:"/\\|?*'
    for char in invalid_chars:
        filename = filename.replace(char, "_")
    # Limit length
    if len(filename) > 200:
        filename = filename[:200]
    return filename


def convert_url_to_pdf(url: str, output_dir: Path) -> Path:
    """
    Convert a single URL to PDF and save it to output_dir.

    Args:
        url: The URL to convert
        output_dir: Directory where PDF will be saved

    Returns:
        Path to the created PDF file

    Raises:
        Exception: If conversion fails
    """
    if not url.startswith(("http://", "https://")):
        raise ValueError(f"Invalid URL format: {url}")

    filename = sanitize_filename(url)
    output_path = output_dir / f"{filename}.pdf"

    print(f"Converting: {url}")
    print(f"Output: {output_path}")

    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)
        page = browser.new_page()

        try:
            page.goto(url, wait_until="networkidle", timeout=60000)
            # Wait a bit for any dynamic content
            page.wait_for_timeout(2000)

            # Generate PDF with print-friendly settings
            page.pdf(
                path=str(output_path),
                format="A4",
                print_background=True,
                margin={
                    "top": "0.5in",
                    "right": "0.5in",
                    "bottom": "0.5in",
                    "left": "0.5in",
                },
            )

            print(f"✓ Successfully created: {output_path}")
            return output_path

        except Exception as e:
            raise Exception(f"Failed to convert {url}: {str(e)}")
        finally:
            browser.close()


def convert_urls_to_pdfs(urls: List[str], output_dir: Path) -> List[Path]:
    """
    Convert multiple URLs to PDFs.

    Args:
        urls: List of URLs to convert
        output_dir: Directory where PDFs will be saved

    Returns:
        List of paths to created PDF files
    """
    output_dir.mkdir(parents=True, exist_ok=True)
    created_pdfs = []

    for url in urls:
        try:
            pdf_path = convert_url_to_pdf(url, output_dir)
            created_pdfs.append(pdf_path)
        except Exception as e:
            print(f"✗ Error: {str(e)}", file=sys.stderr)
            continue

    return created_pdfs


def load_urls_from_file(file_path: Path) -> List[str]:
    """
    Load URLs from a text file (one URL per line).

    Args:
        file_path: Path to the file containing URLs

    Returns:
        List of URLs
    """
    if not file_path.exists():
        raise FileNotFoundError(f"URL file not found: {file_path}")

    urls = []
    with open(file_path, "r", encoding="utf-8") as f:
        for line in f:
            url = line.strip()
            if url and not url.startswith("#"):
                urls.append(url)

    return urls


def main() -> None:
    """Main entry point."""
    script_dir = Path(__file__).parent
    output_dir = script_dir / "pdfs"
    urls_file = script_dir / "urls.txt"

    # Get URLs from command line arguments or file
    if len(sys.argv) > 1:
        urls = sys.argv[1:]
    elif urls_file.exists():
        print(f"Loading URLs from {urls_file}")
        urls = load_urls_from_file(urls_file)
    else:
        print("Usage:")
        print(f"  {sys.argv[0]} <url1> <url2> ...")
        print(f"  Or create a {urls_file} file with one URL per line")
        sys.exit(1)

    if not urls:
        print("No URLs provided.")
        sys.exit(1)

    print(f"\nConverting {len(urls)} URL(s) to PDF...")
    print(f"Output directory: {output_dir}\n")

    created_pdfs = convert_urls_to_pdfs(urls, output_dir)

    print(f"\n✓ Completed: {len(created_pdfs)}/{len(urls)} PDF(s) created")
    if created_pdfs:
        print(f"PDFs saved in: {output_dir}")


if __name__ == "__main__":
    main()
