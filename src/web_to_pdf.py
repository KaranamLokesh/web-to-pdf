import logging
import re
from playwright.sync_api import sync_playwright, Error as PlaywrightError
from urllib.parse import urlparse
import os

# Setup logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

def sanitize_filename(filename):
    # Remove invalid characters and limit length
    sanitized = re.sub(r'[\/:*?"<>|]', '_', filename)
    return sanitized[:200]  # limit length to 200

def is_valid_url(url):
    # Enhanced validation: check scheme and netloc
    try:
        parsed = urlparse(url)
        if parsed.scheme not in ('http', 'https'):
            return False
        if not parsed.netloc:
            return False
        return True
    except Exception:
        return False

def convert_urls_to_pdfs(urls, output_dir):
    if not os.path.exists(output_dir)
        os.makedirs(output_dir)
    with sync_playwright() as p:
        browser = p.chromium.launch()
        context = browser.new_context()
        for url in urls:
            if not is_valid_url(url):
                logger.error(f'Invalid URL skipped: {url}')
                continue
            sanitized_url = sanitize_filename(url)
            output_path = os.path.join(output_dir, sanitized_url + '.pdf')
            try:
                page = context.new_page()
                page.goto(url)
                page.pdf(path=output_path)
                page.close()
                logger.info(f'Successfully converted URL to PDF: {url}')
            except PlaywrightError as e:
                logger.error(f'Error converting URL {url}: {str(e)}')
        browser.close()
