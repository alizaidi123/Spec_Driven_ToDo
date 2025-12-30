# Todo Console Constitution

## Core Principles

### I. No Human/Manual Coding (NON-NEGOTIABLE)
All development must happen via /sp.* commands; No direct human code modifications allowed; Claude Code executes all changes through Spec-Kit Plus; Every code change must be traceable through command history

### II. Agentic Development Stack
Claude Code is the executor; Spec-Kit Plus is the architect; Python version 3.13+ required; Package manager: uv; All development follows the Spec-Driven Development methodology

### III. In-Memory Todo CLI Architecture
Application type: In-memory Todo CLI (NO database, NO file persistence); Code must live under /src with a clean architecture; Use an interactive CLI menu for user interaction

### IV. Five Core Todo Features
Implement exactly 5 features: Add Task, View Tasks, Update Task, Delete Task, Mark Task Complete; Each feature must be fully functional with proper error handling and validation

### V. Spec-Driven Development Compliance
All specs, plans, and task breakdowns must be stored in /specs/history; Every change must have corresponding specification, plan, and task artifacts; Follow the red-green-refactor cycle with proper documentation

### VI. Repository Standards
Final repository must include AGENTS.md, CONSTITUTION.md, README.md, and CLAUDE.md; All files must be properly structured and maintained; Documentation must be comprehensive and up-to-date

## Technology Stack Requirements

- Python version: 3.13+
- Package manager: uv
- Application type: In-memory CLI application
- No database persistence
- No file persistence
- Clean architecture under /src directory

## Development Workflow

- All development via /sp.* commands only
- Create specs before implementation
- Plan architecture before coding
- Break down tasks systematically
- Follow test-driven development practices
- Maintain comprehensive documentation
- Use version control properly

## Governance

Constitution supersedes all other development practices; Amendments require proper documentation and approval through the Spec-Kit Plus system; All PRs/reviews must verify compliance with constitution principles; Code complexity must be justified and documented; Use CLAUDE.md for runtime development guidance

**Version**: 1.0.0 | **Ratified**: 2025-12-28 | **Last Amended**: 2025-12-28
