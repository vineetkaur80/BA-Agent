# BRD Generator (One Agent, One Skill, One Tool)

Implementation of a Business Analyst workflow using:
- **1 Agent** (`agent.py` — `BusinessAnalystAgent`): Analyzes user requirements, identifies missing information, asks follow-up questions, coordinates BRD creation, and validates the output.
- **1 Skill** (`skills/brd_creation_skill.md` + `skill.py`): Defines the BRD structure, required sections, and follow-up rules.
- **1 Tool** (`tool.py` — `create_brd_docx`): Generates and validates a formatted Word document (`.docx`) using `python-docx`.

## Run
```powershell
python main.py
```

Optional: set `OPENAI_API_KEY` to use an LLM for requirement extraction; otherwise it runs in deterministic offline mode out of the box.

## Test
```powershell
python -m unittest test_workflow.py -v
```
