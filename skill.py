"""1. SKILL: Defines what a BRD needs and what questions to ask."""

from pathlib import Path

SKILL_FILE = Path(__file__).parent / "skills" / "brd_creation_skill.md"

# Required BRD sections and the follow-up question for each
BRD_SECTIONS = {
    "Project Objectives": "What is the main goal or business problem?",
    "Scope": "What is in scope and out of scope?",
    "Functional Requirements": "What key features should the system have?",
    "Non-Functional Requirements": "Any security, performance, or uptime needs?",
    "Stakeholders": "Who are the key stakeholders or users?",
    "Expected Outcomes": "What are the expected outcomes or timeline?",
}


def get_brd_skill() -> str:
    """Read the BRD skill instructions."""
    return SKILL_FILE.read_text(encoding="utf-8")
