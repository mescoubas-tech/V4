import os
from typing import Optional
from pdfminer.high_level import extract_text as pdf_extract_text
from docx import Document

def load_text_from_any(path: str) -> str:
    _, ext = os.path.splitext(path.lower())
    if ext in [".txt", ".md", ".log"]:
        with open(path, "r", encoding="utf-8", errors="ignore") as f:
            return f.read()
    if ext == ".pdf":
        return pdf_extract_text(path) or ""
    if ext in [".docx"]:
        return _docx_to_text(path)
    raise ValueError(f"Unsupported file type: {ext}")

def _docx_to_text(path: str) -> str:
    doc = Document(path)
    return "\n".join([p.text for p in doc.paragraphs])
