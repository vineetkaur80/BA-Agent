"""Simple tests for the One-Agent, One-Skill, One-Tool BRD workflow."""

import tempfile
import unittest
from pathlib import Path
from docx import Document

from agent import business_analyst_agent
from skill import BRD_SECTIONS, get_brd_skill
from tool import create_brd_docx


class TestSimpleBRDWorkflow(unittest.TestCase):
    def test_skill_loads(self):
        self.assertIn("Project Objectives", get_brd_skill())
        self.assertEqual(len(BRD_SECTIONS), 6)

    def test_tool_creates_docx(self):
        with tempfile.TemporaryDirectory() as tmp:
            out_file = Path(tmp) / "test_brd.docx"
            msg = create_brd_docx(
                "Leave Portal",
                {section: "Sample details" for section in BRD_SECTIONS},
                filename=str(out_file),
            )
            self.assertIn("validated", msg.lower())
            self.assertTrue(out_file.exists())

            doc = Document(str(out_file))
            text = "\n".join(p.text for p in doc.paragraphs)
            self.assertIn("Project Objectives", text)

    def test_agent_workflow(self):
        answers = iter([
            "Automate leave approvals",
            "In: Leave form; Out: Payroll",
            "Submit and approve leave",
            "99.9% uptime, SSO login",
            "HR and Employees",
            "50% faster approvals",
        ])
        with tempfile.TemporaryDirectory() as tmp:
            out_file = Path(tmp) / "agent_brd.docx"
            result = business_analyst_agent(
                "Build a leave management system",
                filename=str(out_file),
                input_fn=lambda _prompt: next(answers),
            )
            self.assertIn("validated", result.lower())
            self.assertTrue(out_file.exists())


if __name__ == "__main__":
    unittest.main()
