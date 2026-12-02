# GOBP Hierarchical Multi-Agent Orchestration Ledger

This repository enforces a strict 80/20 Execution Architecture split across three autonomous model layers based on budget, logic depth, and compute weight.


## 📊 The 3-Tier Multi-Agent Model Routing Rules

### 🧠 Layer 1: The Planning & Review Layer (Architect)
- **Target Models:** State-of-the-Art Frontier Engines (e.g., Claude 3.5 Sonnet, GPT-4o, Gemini 1.5 Pro).
- **Scope:** High-Level Epic Management, Architecture Sign-offs, Cross-Module Integration Reviews.
- **Execution Rule:** Evaluates system-wide rules (`api_specification.yaml`, `AGENTS.md`). It reviews all generated Pull Requests *before* human intervention to ensure no predatory compound interest code loops have leaked into the logic.

### 🧭 Layer 2: The Contextual Story Layer (Scout)
- **Target Models:** Reasonably Smart, Cost-Efficient Models (e.g., GPT-4o-mini, Claude 3.5 Haiku, Gemini Flash).
- **Scope:** Feature Extraction, Component Design, Translating Epics into clean, isolated `.md` step-by-step developer tasks.
- **Execution Rule:** Constrained to a single module directory (e.g., `core/engines/`). It creates the mock files and defines the local test boundary assertions.

### 🔧 Layer 3: The Efficient Execution Layer (Grunt Worker)
- **Target Models:** Ultra-Fast, Light-Compute Engines (e.g., GitHub Copilot Fast-Inline Code Gen, local small models).
- **Scope:** Writing code text, populating arrays, building basic `Decimal` mapping converters, generating test boilerplates.
- **Execution Rule:** Restricted strictly to single-file buffers. It has no visibility into the wider architecture map, preventing token bloat and optimizing raw, fast execution speed.

## 🚀 The Self-Evolution Progress Workflow
Before a human engineer jumps into any branch or PR loop, the repo must auto-advance through this execution ladder:

1. **Epic Intake:** Layer 1 ingests the global issue and appends an execution note to `docs/roadmap/`.
2. **Story Slicing:** Layer 2 breaks the roadmap note into specific atomic coding briefs and passes them to temporary branch worktrees.
3. **Grunt Typing:** Layer 3 is activated inside the file tree to write line-by-line implementations and local validations.
4. **Autonomous Review:** Layer 1 crawls the final output, runs `pytest core/`, confirms simple-interest alignment, and tags the PR as `Ready for Human Merge`.


                  ┌────────────────────────────────────────┐
                  │        LAYER 1: THE ARCHITECT          │
                  │   Frontier Model / Creative / Global   │
                  │   Tracks Epics, Roadmap & Reviews PRs  │
                  └───────────────────┬────────────────────┘
                                      ▼
                  ┌────────────────────────────────────────┐
                  │         LAYER 2: THE SCOUT            │
                  │  Mid-Tier Model / Contextual / Local   │
                  │  Breaks Epics down to Isolated Stories │
                  └───────────────────┬────────────────────┘
                                      ▼
                  ┌────────────────────────────────────────┐
                  │      LAYER 3: THE GRUNT WORKER         │
                  │  Efficient Model / Single-File Inline  │
                  │  Generates Diffs, Docs, Specs & Tests  │
                  └────────────────────────────────────────┘
