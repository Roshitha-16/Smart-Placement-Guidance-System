import fitz
from docx import Document

def extract_text(file):
    if file.name.lower().endswith(".pdf"):
        with fitz.open(
            stream=file.getvalue(),
            filetype="pdf"
        ) as doc:
            return "\n".join(
                page.get_text() for page in doc
            )

    elif file.name.lower().endswith(".docx"):
        doc = Document(file)
        return "\n".join(
            p.text for p in doc.paragraphs
        )

    return ""