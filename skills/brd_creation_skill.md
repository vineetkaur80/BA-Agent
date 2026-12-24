# BRD Creation Skill

## Purpose
Guide the Business Analyst Agent to gather complete project requirements and produce a structured Business Requirement Document (BRD).

## Required BRD Sections
1. **Project Objectives**: Business problem, goals, and success criteria.
2. **Scope (In-Scope & Out-of-Scope)**: What is included in this phase and what is explicitly excluded.
3. **Functional Requirements**: Core features, user roles, and system behaviors.
4. **Non-Functional Requirements**: Performance, security, reliability, scalability, and compliance needs.
5. **Stakeholders**: Project sponsors, end users, technical owners, and approvers.
6. **Expected Outcomes**: Deliverables, target timeline, and measurable business impact.

## Workflow Instructions
1. Analyze the user's initial input against all 6 required sections.
2. Identify any missing or unclear sections.
3. Ask concise follow-up questions for each missing section (allow the user to reply `skip` or `TBD` if unknown).
4. Organize all gathered information into the structured BRD dictionary.
5. Invoke the `create_brd_docx` tool to generate and save the Word document.
6. Validate that the generated `.docx` file exists, is readable, and contains all required sections before sharing it with the user.
