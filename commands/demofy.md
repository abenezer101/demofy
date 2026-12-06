---
description: Build, refactor, or audit a codebase-verified, auto-playing interactive product demo using the Demofy workflow
argument-hint: "[target: e.g. hero, /features/flashcards, or audit <path>]"
---

Invoke and follow the `building-interactive-demos` skill (`skills/building-interactive-demos/SKILL.md`) for this request:

$ARGUMENTS

Execute all 7 phases in order:
1. **Codebase Inspection & Fidelity Map** — Read the real app shell, design tokens, target views, and data schemas before writing demo code.
2. **Architecture & Fixed-Canvas Setup** — Use `ScaledDesktopCanvas` + `DemoFrame` with zero viewport breakpoints (`sm:`, `md:`, `lg:`, `xl:`, `2xl:`).
3. **Deterministic Data & Pure Views** — 100% pure presentational client components (zero auth, zero backend/network calls).
4. **Micro-Interactions & Per-Stage Timing** — Wire `useDemoStageMachine` with `IntersectionObserver`, `visibilitychange`, and `prefers-reduced-motion` guards.
5. **Presentation Framing & Layout Alignment** — Hero shadow framing or clean secondary framing with top-aligned (`items-start`) copy.
6. **Static Audit Script Verification** — Run `python skills/building-interactive-demos/scripts/audit_demo.py <path-to-demo-dir>` and fix every `ERROR`.
7. **Agentic Watch-Review-Fix Loop** — Invoke the `demo-reviewer` subagent (`agents/demo-reviewer.md`) on Desktop (`1440x900`) and Mobile (`390x844`) and iterate (max 3 rounds) until it returns `VERDICT: PASS`.
