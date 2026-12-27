# Reads CVs (PDF, Word or text). This goes beyond the notebook, so it is ready-made.
import re
from pypdf import PdfReader
from docx import Document


def read_cv(uploaded):
    """Return the text inside an uploaded file, or "" if it cannot be read."""
    name = uploaded.name.lower()
    try:
        if name.endswith(".pdf"):
            return "\n".join(page.extract_text() or "" for page in PdfReader(uploaded).pages)
        if name.endswith(".docx"):
            doc = Document(uploaded)
            lines = [p.text for p in doc.paragraphs]
            for table in doc.tables:          # many CVs put skills in tables
                for row in table.rows:
                    lines += [cell.text for cell in row.cells]
            return "\n".join(lines)
        return uploaded.getvalue().decode("utf-8", errors="ignore")
    except Exception:
        return ""


def find_skills(text, wanted):
    """Which of the wanted skills appear in the text as whole words."""
    text = " ".join(text.lower().split())
    return [skill for skill in wanted
            if re.search(r"(?<![a-z0-9])" + re.escape(skill) + r"(?![a-z0-9+#])", text)]
