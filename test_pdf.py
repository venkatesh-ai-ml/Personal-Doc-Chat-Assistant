import os
import sys
from PyPDF2 import PdfReader

# Set stdout to UTF-8
if sys.stdout.encoding != 'utf-8':
    sys.stdout.reconfigure(encoding='utf-8')

print("Testing PDF extraction...")
file_path = "d:/personal-doc-chat-assistant/data/raw/Machine Learning Book.pdf"
if os.path.exists(file_path):
    print(f"File exists: {file_path}")
    reader = PdfReader(file_path)
    print(f"Num pages: {len(reader.pages)}")
    text = reader.pages[0].extract_text()
    print("Page 1 extraction:")
    print(text[:500])
else:
    print(f"File NOT found: {file_path}")
