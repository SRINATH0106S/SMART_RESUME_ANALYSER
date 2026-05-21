# resume_parser.py

import docx2txt
import pytesseract
from pdfminer.high_level import extract_text
from PIL import Image
import os

def parse_resume(filepath):
    ext = os.path.splitext(filepath)[1].lower()

    if ext == '.pdf':
        text = extract_text(filepath)
    elif ext == '.docx':
        text = docx2txt.process(filepath)
    elif ext in ['.png', '.jpg', '.jpeg']:
        text = pytesseract.image_to_string(Image.open(filepath))
    elif ext == '.txt':
        with open(filepath, 'r', encoding='utf-8') as f:
            text = f.read()
    else:
        text = ''

    return text