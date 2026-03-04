import PyPDF2
import sys

pdf_path = r'c:\software_project\Smart_Distribution_ERP ver 2\Smart distribution.pdf'
output_path = r'c:\software_project\Smart_Distribution_ERP ver 2\extracted_content.txt'

reader = PyPDF2.PdfReader(pdf_path)
num_pages = len(reader.pages)
print(f'Total pages: {num_pages}', file=sys.stderr)

# Extract all text
full_text = []
for i, page in enumerate(reader.pages):
    text = page.extract_text()
    if text:
        full_text.append(f'--- Page {i+1} ---')
        full_text.append(text)
        full_text.append('')  # Empty line between pages
    print(f'Processed {i+1}/{num_pages} pages...', file=sys.stderr)

# Write to file
with open(output_path, 'w', encoding='utf-8') as f:
    f.write('\n'.join(full_text))

print(f'Output written to {output_path}', file=sys.stderr)
