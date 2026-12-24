"""3. AGENT: Business Analyst that coordinates the Skill and Tool."""

from skill import BRD_SECTIONS, get_brd_skill
from tool import create_brd_docx


def business_analyst_agent(user_input: str, filename: str = "BRD.docx", input_fn=input) -> str:
    """Analyze requirements, ask follow-up questions if missing, and generate the BRD."""
    _skill = get_brd_skill()  # Loaded instructions for how to build a BRD
    print("Agent: Analyzing requirements...")

    brd_data = {}
    for section, question in BRD_SECTIONS.items():
        # Simple check: if the section keyword isn't mentioned, ask a follow-up question
        if section.lower() in user_input.lower():
            brd_data[section] = user_input
        else:
            answer = input_fn(f"Agent ({section} missing) -> {question} ")
            brd_data[section] = answer.strip() or "TBD"

    print("Agent: Creating and validating Word document...")
    return create_brd_docx(project_title=user_input[:50], brd_data=brd_data, filename=filename)
