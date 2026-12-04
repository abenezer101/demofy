# Agentic Watch-Review-Fix Loop Protocol

Interactive demos frequently look fine in code while hiding subtle visual defects at runtime: clipped sidebars, leaked Tailwind `sm:`/`md:` breakpoints on mobile, desynchronized timers, or off-brand colors.

This protocol defines how the **Builder Agent** delegates live visual inspection to a **Reviewer Agent** (`agents/demo-reviewer.md`) and iterates until the demo passes every check.

---

## Loop Architecture

```text
Builder Agent (builds/edits demo)
       │
       ▼
Static Audit (audit_demo.py + typecheck)
       │
       ▼
Reviewer Agent (opens live preview in browser)
   ├── Watches full playback cycle on Desktop (1440×900)
   ├── Watches full playback cycle on Mobile  (390×844)
   ├── Compares against real app source / design tokens
   └── Returns structured Review Report (PASS / NEEDS_FIX)
       │
       ├── If NEEDS_FIX → Builder applies targeted fixes (max 3 rounds)
       └── If PASS      → Complete & report verified results to user
```

---

## Step 1: Prepare a Live Preview Target

Before invoking the Reviewer Agent, ensure the app's dev server is running (or know the preview URL, e.g., `http://localhost:3000` and any `/features/*` routes).

> If the environment restricts starting a local server or opening a browser, fall back to a **Static + DOM-Structure Review** where the Reviewer Agent inspects all demo source files, reused child components, CSS rules, and `audit_demo.py` output.

---

## Step 2: Invoke the Reviewer Agent

### In Google Antigravity
Use `invoke_subagent` with the `browser` subagent (for live browser watching) or `self` (for code + browser review):

- **TypeName**: `browser` (when inspecting a live URL) or `self` (when combining browser + codebase fidelity audit)
- **Role**: `Demo Visual Reviewer`
- **Prompt**: Pass the structured prompt template below.

### In Claude Code
Invoke the bundled `demo-reviewer` subagent defined in `agents/demo-reviewer.md` (with Playwright / Chrome DevTools MCP or browser tool if available).

---

## Step 3: Reviewer Prompt Template

Fill in the bracketed values and send this exact brief to the Reviewer Agent:

```markdown
You are the Demo Visual Reviewer for [PRODUCT_NAME].

Target URL(s): [URL_LIST, e.g. http://localhost:3000, http://localhost:3000/features/flashcards]
Demo Source Files: [DEMO_DIR_PATH]
Reference App Files: [REAL_APP_FILES_FOR_COMPARISON]

Your job is to WATCH and REVIEW the interactive demo(s) and return a structured PASS / NEEDS_FIX report.

Checklist to verify:
1. **Desktop Playback (1440×900)**:
   - Watch at least one full auto-loop cycle.
   - Verify transitions are smooth pure opacity crossfades (no jarring layout jumps).
   - Verify typography, brand colors, icons, sidebar, and shadows match the real app.
   - Verify interactive micro-animations (typing, streaming, flips, sidebars) complete cleanly without text clipping or overflow.
2. **Mobile Proportional Scaling (390×844)**:
   - Resize viewport to 390×844.
   - Confirm the demo looks like an exact miniature of the desktop view.
   - Flag ANY element that stacks vertically, hides, wraps awkwardly, or overflows horizontally (this usually indicates a leaked sm:/md:/lg: class or fixed width).
3. **Layout Alignment & Framing**:
   - On hero sections, confirm the DemoFrame shadow and bezel feel balanced.
   - On two-column feature sections, confirm accompanying text aligns to the TOP of the demo container (not awkwardly centered vertically).
4. **Runtime Health**:
   - Check browser console for React hydration warnings, runtime errors, or 404 assets.

Return format:
- **VERDICT**: `PASS` or `NEEDS_FIX`
- **CRITICAL / HIGH ISSUES** (must fix): `[file/selector] — description + exact fix`
- **POLISH SUGGESTIONS** (optional): brief bullet points
```

---

## Step 4: Iterate & Exit Criteria

- **Iteration Cap**: Run at most **3 review-fix cycles** to avoid infinite perfectionism loops.
- **Re-Audit After Fixes**: After every fix round, re-run `audit_demo.py` and typecheck before sending the updated build back to the Reviewer Agent.
- **Done Condition**: Reviewer returns `VERDICT: PASS` with zero critical/high issues and zero console/hydration errors.
