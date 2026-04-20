from flask import Flask, request, render_template_string, send_file
import io
import pdfkit
import validators

app = Flask(__name__)

HTML_TEMPLATE = '''
<!doctype html>
<title>URL to PDF Generator</title>
<h1>Enter URLs to generate PDFs</h1>
<form method=post>
  <textarea name=urls rows=10 cols=80 placeholder="Enter one or more URLs, each on a new line"></textarea><br>
  <input type=submit value="Generate PDFs">
</form>
{% if error %}
<p style="color: red;">{{ error }}</p>
{% endif %}
{% if pdfs %}
<h2>Generated PDFs</h2>
<ul>
  {% for filename in pdfs %}
    <li><a href="/download/{{ filename }}">{{ filename }}</a></li>
  {% endfor %}
</ul>
{% endif %}
'''

# In-memory store for generated PDFs (filename -> bytes)
pdf_store = {}

@app.route('/', methods=['GET', 'POST'])
def home():
    error = None
    generated_files = []
    if request.method == 'POST':
        urls_text = request.form.get('urls', '')
        urls = [url.strip() for url in urls_text.splitlines() if url.strip()]
        if not urls:
            error = 'Please enter at least one URL.'
            return render_template_string(HTML_TEMPLATE, error=error)

        # Validate all URLs
        for url in urls:
            if not (validators.url(url) and url.lower().startswith(('http://', 'https://'))):
                error = f'Invalid URL detected: {url}'
                return render_template_string(HTML_TEMPLATE, error=error)

        # Generate PDFs
        for idx, url in enumerate(urls):
            try:
                # Use pdfkit to generate PDF from URL
                pdf_bytes = pdfkit.from_url(url, False)
                filename = f'document_{idx+1}.pdf'
                pdf_store[filename] = pdf_bytes
                generated_files.append(filename)
            except Exception as e:
                error = f'Error generating PDF for {url}: {str(e)}'
                return render_template_string(HTML_TEMPLATE, error=error)

        return render_template_string(HTML_TEMPLATE, pdfs=generated_files)
    return render_template_string(HTML_TEMPLATE)

@app.route('/download/<filename>')
def download_pdf(filename):
    pdf_bytes = pdf_store.get(filename)
    if not pdf_bytes:
        return 'File not found', 404
    return send_file(io.BytesIO(pdf_bytes), mimetype='application/pdf', as_attachment=True, download_name=filename)

if __name__ == '__main__':
    # Run with debug=False for production
    app.run(host='0.0.0.0', port=5000, debug=False)
