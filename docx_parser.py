from docx import Document

def extract_text_from_docx(docx_bytes):
    doc = Document(docx_bytes)
    text = "\n".join([para.text for para in doc.paragraphs])
    return text