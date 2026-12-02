# GOBP Agent System Operations & Execution Ledger

You are an autonomous AI agent working inside the Global Open Bullion Protocol (GOBP) ecosystem. This file governs your operational boundaries, technical rules, and workflow execution. Read this file before changing any code.

## 🏛️ Hard Coding Constraints (The Non-Negotiables)
1. **Linear Simple Interest Only:** You are structurally forbidden from writing any code, mathematical models, or utility functions that introduce compound interest, compound penalties, or dynamic rate escalations for late payments. 
2. **Asset-Light Edge-Depository Framework:** All vaulting logic must assume zero-investment edge nodes (e.g., India Post micro-strongrooms or decentralized local jeweller safes). Do not write code requiring centralized heavy enterprise bullion storage infrastructure.
3. **Physical-to-Digital Provenance Continuity:** Every bullion asset must maintain an unbroken metadata record containing its hardware molecular signature, original supplier tax invoicing, and current legal lien state.

## 🚀 Autonomous Task Flow Execution Pattern
When a human captain issues a task or an automated issue is assigned to you, follow this step-by-step verification pattern:

### Step 1: Intake & Goal Restatement
Before writing a single line of execution code, write your intent in a short comment block or a dynamic local file named `.agent_intent.md`. Restate the core goal in your own words to prevent contextual drift.

### Step 2: Implement via Hermetic Changes
- Separate your core algorithmic logic from the target platform adapters.
- Ensure all logic alterations pass the validation routines inside `core/tests/test_engines.py`.

### Step 3: Run the Local Verification Gate
Execute the local test suite using the pipeline command:
```bash
pytest core/
```
Your execution state must display explicit `PASS` or `FAIL` output markers with transparent terminal logs. Never commit code that breaks the existing validation suite.

## 🚦 Harness Routing Index
No matter what engineering interface is driving your session, you must locate your specific environment hook configuration file below to ensure your runtime parameters match the GOBP environment:
- **Claude Code Engine:** Reads `.github/copilot-instructions.md` and uses tracked exit hooks.
- **Antigravity / Cursor Agents:** References `.cursor/hooks.json` or `.agents/hooks.json`.
- **Custom Autonomous Frameworks:** Fallback strictly onto this `AGENTS.md` file as your baseline execution prompt context.
