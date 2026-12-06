---
name: building-interactive-demos
description: >-
  Builds codebase-verified, auto-playing interactive product demos and animated
  feature illustrations for websites and SaaS applications. Includes a fixed-canvas
  proportional scaling architecture for mobile fidelity, zero-auth presentational
  isolation, realistic micro-interactions, static audit scripts, and an agentic
  watch-review-fix loop that invokes a visual reviewer subagent to inspect and
  refine live playback. Triggered by `/demofy` or when creating hero product
  demos, feature showcase animations, replacing static illustrations with live
  UI demos, or auditing existing interactive demos.
license: MIT
metadata:
  author: Abenezer (@abenezer101)
  github: https://github.com/abenezer101/demofy
  version: "1.1.0"
  category: frontend-engineering
  tags:
    - interactive-demo
    - saas
    - product-showcase
    - frontend
    - animation
    - agentic-review
---

# Demofy: Building Codebase-Verified Interactive Product Demos

Build high-fidelity, auto-playing interactive product demos for any website or SaaS application—verified directly against the real codebase and refined by an autonomous visual reviewer agent.

## When to Use This Skill

- Building a hero product demo on a landing page that showcases the real authenticated app.
- Replacing static SVG/image feature illustrations with live, animated mini-demos of each feature.
- Refactoring a broken or cramped mobile demo to preserve desktop layout fidelity via proportional scaling.
- Auditing an existing demo for visual drift, auth/API leaks, or responsive breakpoint breakage.

---

## Core Non-Negotiable Rules

1. **Inspect Before Designing**: Never invent UI from memory. Read the actual application shell, navigation, feature pages, design tokens, and data types before writing a single line of demo code.
2. **Zero Auth & Zero Backend**: Demo components must be 100% pure presentational client components—no auth providers, no `fetch`/`axios`, no database clients, no real user data.
3. **Desktop-First Proportional Scaling**: Render every demo inside a fixed desktop canvas (e.g., `1200x675` for hero, `980x612` for feature sections) scaled proportionally via `ResizeObserver`. **Never** use viewport breakpoint prefixes (`sm:`, `md:`, `lg:`, `xl:`, `2xl:`) inside demo components—CSS media queries respond to the browser viewport, not the scaled container, causing messy mobile layouts.
4. **Pure Fade Transitions**: Crossfade between demo views using opacity (`transition-opacity`). Avoid jarring vertical slide-ins on view swaps.
5. **Respect User & Browser Lifecycle**: Pause playback when scrolled out of view (`IntersectionObserver`), when the browser tab is hidden (`visibilitychange`), and freeze on the clearest representative frame when `prefers-reduced-motion: reduce` is active.
6. **Watch, Review, and Iterate**: Never stop at "it compiles." Invoke the **Demo Reviewer Agent** to watch live playback on desktop and mobile viewports, compare against the real app, and fix visual or timing defects before finishing.

---

## Workflow Checklist

Track progress through all 7 phases:

```markdown
- [ ] Phase 1: Codebase Inspection & Fidelity Map
- [ ] Phase 2: Architecture & Fixed-Canvas Setup
- [ ] Phase 3: Deterministic Data & Pure Views
- [ ] Phase 4: Micro-Interactions & Per-Stage Timing
- [ ] Phase 5: Presentation Framing & Layout Alignment
- [ ] Phase 6: Static Audit Script Verification
- [ ] Phase 7: Agentic Watch-Review-Fix Loop
```

---

## Phase 1: Codebase Inspection & Fidelity Map

Before coding, inspect the real application to extract exact visual ground truth:

- **App Shell**: Locate the authenticated layout (sidebar width, collapsed/expanded states, top bar, breadcrumbs, brand logo treatment, active nav pill style).
- **Design Tokens**: Read `globals.css`, `tailwind.config.*`, or the project's design system doc for exact hex colors, typography, radii, borders, and elevation shadows.
- **Target Views**: Read each real feature page/component you plan to demo. Note exact labels, empty/populated states, icons, button hierarchy, and interactive panels (e.g., AI sidebars, modals, drawers).
- **Data Schemas**: Inspect TypeScript interfaces or API response shapes so mock data matches real copy density and field names.

> For the complete 1:1 visual audit list, read [references/fidelity-checklist.md](./references/fidelity-checklist.md).

---

## Phase 2: Architecture & Fixed-Canvas Setup

Organize demo code in an isolated directory (e.g., `src/components/demo/` or `src/components/hero/`):

```text
demo/
├── ScaledDesktopCanvas.tsx   # Fixed-size desktop canvas scaled by ResizeObserver
├── DemoFrame.tsx             # Branded bezel + layered SaaS shadow wrapper
├── demoData.ts               # Deterministic, domain-accurate mock fixtures
├── demoStageMachine.ts       # Per-stage timing, viewport & visibility gating
├── DemoIcons.tsx             # Exact icons matching the real app
├── DemoViews.tsx             # Pure presentational feature views
└── ProductDemo.tsx           # Orchestrator (auto-loop + optional click-to-jump)
```

Drop-in starter templates are provided in:
- [resources/ScaledDesktopCanvas.tsx](./resources/ScaledDesktopCanvas.tsx)
- [resources/DemoFrame.tsx](./resources/DemoFrame.tsx)
- [resources/demo-stage-machine.ts](./resources/demo-stage-machine.ts)

### Critical Mobile Scaling Rule
If you reuse a real app component inside a demo view (e.g., a metric card or chart), **audit that reused component** for `sm:`/`md:`/`lg:` classes or `window.innerWidth` hooks. Either create a breakpoint-free demo clone or strip responsive overrides so mobile renders an exact miniature of desktop.

---

## Phase 3: Deterministic Data & Pure Views

- **Real Copy, Real Density**: Populate cards, tables, chats, and charts with believable domain data—never "Lorem ipsum" or "Test 123".
- **Shared Chrome**: Reuse the exact sidebar/topbar chrome across views so stage transitions feel like a real user navigating the app.
- **Feature-Page Isolation**: When building demos for individual `/features/[slug]` pages, render the same authentic app shell locked to that feature's specific workflow (e.g., 2-3 sub-stages showing the feature in action) rather than cycling through unrelated modules.

---

## Phase 4: Micro-Interactions & Per-Stage Timing

Static screenshots feel dead; chaotic animations feel cheap. Use purposeful, domain-authentic micro-interactions with tailored per-stage durations:

- **Overview / Dashboard**: `3000–4000ms` (let users scan KPIs and layout).
- **Interactive Tool (e.g., Flashcards, Kanban, Filters)**: `5500–7500ms` (perform 1-2 crisp state transitions, then show the payoff).
- **Multi-Step Flow (e.g., Quiz + AI Explanation, Form + Result)**: `8000–12000ms` (trigger an intentional edge case like a wrong answer, then reveal the product's killer helper).
- **Live Streaming / AI Chat**: `9000–14500ms` (character-by-character user typing, brief thinking indicator, smooth word-by-word response streaming, auto-scroll).

> For ready-to-adapt animation recipes, read [references/animation-patterns.md](./references/animation-patterns.md).

---

## Phase 5: Presentation Framing & Layout Alignment

- **Hero Demo**: Wrap in `DemoFrame` with subtle top/bottom layered brand shadow for flagship SaaS depth.
- **Secondary / Feature Section Demos**: Disable heavy drop shadows (`noShadow` / `showGlow={false}`) so repeated demos on a long page stay clean and airy.
- **Two-Column Feature Layouts**: Align accompanying marketing copy to the **top** of the demo (`items-start`) rather than vertically centering it, so headlines sit level with the app chrome.

---

## Phase 6: Static Audit Script Verification

Run the bundled static auditor against your demo directory before visual review:

```bash
python skills/building-interactive-demos/scripts/audit_demo.py --help
python skills/building-interactive-demos/scripts/audit_demo.py <path-to-demo-dir>
```

The auditor checks for:
- Forbidden responsive viewport prefixes (`sm:`, `md:`, `lg:`, `xl:`, `2xl:`) inside demo files.
- Auth, database, or network leaks (`fetch(`, `axios`, `supabase`, `clerk`, `useSession`, etc.).
- Missing lifecycle guards (`IntersectionObserver`, `visibilitychange`, `prefers-reduced-motion`).
- Placeholder copy (`lorem ipsum`, `TODO`, `FIXME`).

Fix every `ERROR` finding before proceeding to Phase 7.

---

## Phase 7: Agentic Watch-Review-Fix Loop

After type-checking (`tsc --noEmit` or project build) and passing the static audit, **invoke a Reviewer Agent** to visually watch the live demo and critique it from a user's perspective.

1. Read [references/agentic-review-loop.md](./references/agentic-review-loop.md) for the exact orchestration protocol and subagent prompt.
2. Spawn the reviewer subagent (using `agents/demo-reviewer.md` in Claude Code, or `invoke_subagent` with the `browser` / `self` agent in Antigravity).
3. Have the reviewer inspect:
   - **Desktop viewport (`1440x900`)**: Full playback cycle, visual alignment, typography, contrast, and 1:1 fidelity vs. the real app.
   - **Mobile viewport (`390x844`)**: Verify proportional scaling—zero clipped text, zero stacked/squished inner elements, zero horizontal page overflow.
   - **Console & Hydration**: Zero React hydration mismatches, runtime errors, or infinite re-render warnings.
4. Apply every critical/high fix reported by the reviewer, re-run `audit_demo.py`, and re-verify with the reviewer until it returns **PASS** (maximum 3 review iterations).

---

## Packaging & Distribution

To validate and package this skill into a distributable ZIP for registries or manual sharing:

```bash
python skills/building-interactive-demos/scripts/package_skill.py --help
python skills/building-interactive-demos/scripts/package_skill.py
```

For publishing to Claude Marketplace, `skills.sh`, and Google Antigravity, see [references/registry-publishing.md](./references/registry-publishing.md).
