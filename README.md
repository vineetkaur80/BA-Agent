# Business Analyst BRD Agent (One Agent, One Skill, One Tool)

A simple, modular implementation of an AI Business Analyst workflow that gathers project requirements, asks follow-up questions for missing details, and generates a validated Word document (`BRD.docx`).

---

## Architecture

This project separates responsibilities into **three core components**:

1. **One Agent (`agent.py`) — Business Analyst**
   - Acts as the coordinator.
   - Reads the user's initial business problem or requirements.
   - Uses the Skill to identify missing BRD sections.
   - Asks targeted follow-up questions for any missing information.
   - Passes the completed requirements to the Tool and returns the validation result.

2. **One Skill (`skill.py` + `skills/brd_creation_skill.md`) — BRD Creation Knowledge**
   - Defines the instructions and structured format for a Business Requirement Document:
     1. **Project Objectives**
     2. **Scope** (In-Scope & Out-of-Scope)
     3. **Functional Requirements**
     4. **Non-Functional Requirements**
     5. **Stakeholders**
     6. **Expected Outcomes**
   - Maps each section to a follow-up question when details are missing.

3. **One Tool (`tool.py`) — Word Document Generator**
   - `create_brd_docx()` builds a formatted `.docx` file using `python-docx`.
   - Validates that the generated file exists on disk and is non-empty before returning the result.

---

## Workflow

1. **Input:** User provides a business problem or project requirements.
2. **Analyze:** The Agent checks the input against the 6 required sections defined in the Skill.
3. **Follow-up:** If any section is missing, the Agent asks follow-up questions (blank answers default to `TBD`).
4. **Generate:** The Agent calls `create_brd_docx()` to write `BRD.docx`.
5. **Validate & Share:** The Tool verifies the `.docx` file is valid and returns the file path / download link.

---

## Project Structure

```text
.
├── app.py                        # Web UI server (http://127.0.0.1:8000)
├── main.py                       # CLI entry point
├── agent.py                      # Business Analyst Agent logic
├── skill.py                      # BRD sections, follow-up questions & skill loader
├── tool.py                       # Word (.docx) generator & validator
├── test_workflow.py              # Unit & end-to-end tests
├── skills/
│   └── brd_creation_skill.md     # BRD creation instructions & template
└── README.md
```

---

## Prerequisites

- **Python 3.10+**
- **`python-docx`**:
  ```bash
  pip install python-docx
  ```

---

## How to Run

### Option 1: Web UI (Recommended)
```bash
python app.py
```
Open **http://127.0.0.1:8000** in your browser:
1. Enter your business problem or requirements and click **Analyze Requirements**.
2. Answer the follow-up questions for missing sections.
3. Click **Generate & Validate BRD (.docx)** and click **Download BRD.docx**.

### Option 2: Command Line (CLI)
```bash
python main.py
```
Follow the interactive prompts in the terminal. The generated document is saved as `BRD.docx` in the project root.

---

## Running Tests

```bash
python -m unittest test_workflow.py -v
```

---

## Note on AI Model Usage

For an easy local demo with zero API key setup, `agent.py` currently uses lightweight rule-based Python logic to detect missing sections. In production, the analysis step inside `business_analyst_agent()` can be connected to any LLM (such as **Gemini**, **GPT-4o**, or **Claude**) to parse free-text requirements automatically.
