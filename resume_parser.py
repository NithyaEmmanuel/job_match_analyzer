"""
resume_parser.py
------------------
Handles turning an uploaded file (PDF / DOCX / TXT) into plain text
that the analyzer can work with.

Streamlit gives us an "UploadedFile" object (file-like), so each
function here accepts that directly.
"""

import pdfplumber
import docx2txt
import io


def extract_text_from_pdf(uploaded_file):
    """Extract text from a PDF file uploaded via Streamlit."""
    text = ""
    with pdfplumber.open(uploaded_file) as pdf:
        for page in pdf.pages:
            page_text = page.extract_text()
            if page_text:
                text += page_text + "\n"
    return text


def extract_text_from_docx(uploaded_file):
    """Extract text from a .docx file uploaded via Streamlit."""
    # docx2txt needs a file path or a file-like object with .read()
    text = docx2txt.process(io.BytesIO(uploaded_file.read()))
    return text


def extract_text_from_txt(uploaded_file):
    """Extract text from a plain .txt file."""
    return uploaded_file.read().decode("utf-8", errors="ignore")


def parse_uploaded_file(uploaded_file):
    """
    Master function: detects file type by extension and routes
    to the correct extractor. Returns plain text string.
    """
    if uploaded_file is None:
        return ""

    filename = uploaded_file.name.lower()

    if filename.endswith(".pdf"):
        return extract_text_from_pdf(uploaded_file)
    elif filename.endswith(".docx"):
        return extract_text_from_docx(uploaded_file)
    elif filename.endswith(".txt"):
        return extract_text_from_txt(uploaded_file)
    else:
        raise ValueError("Unsupported file type. Please upload PDF, DOCX, or TXT.")