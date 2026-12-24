"""2. TOOL: Creates, saves, and validates the BRD Word document (.docx)."""

import os
from docx import Document


def create_brd_docx(project_title: str, brd_data: dict, filename: str = "BRD.docx") -> str:
    """Build a Word document from brd_data, save it, and validate it."""
    doc = Document()
    doc.add_heading(f"Business Requirement Document: {project_title}", level=0)

    for section, details in brd_data.items():
        doc.add_heading(section, level=1)
        doc.add_paragraph(details or "TBD")

    doc.save(filename)

    # Validate the saved Word document
    if os.path.exists(filename) and os.path.getsize(filename) > 0:
        return f"BRD validated and saved to {os.path.abspath(filename)}"
    return "Error: BRD document validation failed."
