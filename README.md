<p align="center">
  <img src="./assets/demofy-banner.jpg" alt="Demofy — Codebase-Verified Interactive Product Demos" width="100%" />
</p>

# Demofy 

**Build codebase-verified, auto-playing interactive product demos for any website or SaaS application — complete with an autonomous visual reviewer agent.**

Created by **Abenezer** ([@abenezer101](https://github.com/abenezer101)) · MIT License · Compatible with **Claude Code**, **Claude Marketplace**, **Google Antigravity**, **skills.sh**, **Cursor**, and **Codex**.

---

## Why Demofy?

Most AI-generated landing page demos look fake, drift from the real product, leak auth/API calls, or collapse into a cramped mess on mobile phones.

`demofy` encodes a battle-tested 7-phase engineering workflow:

1. **Codebase-First Inspection**: Reads the real app shell, routes, icons, design tokens, and data schemas before writing a line of demo code.
2. **Zero-Auth Presentational Isolation**: 100% deterministic client components—no auth hooks, no backend calls, no real customer data.
3. **Proportional Desktop Canvas Scaling (`ScaledDesktopCanvas`)**: Renders demos at fixed desktop dimensions (`1200×675` / `980×612`) and CSS-scales them smoothly via `ResizeObserver` so mobile phones see a crisp miniature of the real desktop product instead of broken responsive stacking.
4. **Authentic Micro-Interactions & Per-Stage Timing**: Pure opacity crossfades, character-by-character typing, word-by-word AI streaming, 3D flip cards, contextual AI sidebars, plus `IntersectionObserver`, `visibilitychange`, and `prefers-reduced-motion` guards.
5. **Static Audit Script (`audit_demo.py`)**: Automatically catches leaked `sm:`/`md:`/`lg:` responsive classes, auth/network imports, missing lifecycle guards, and placeholder copy.
6. **Agentic Watch-Review-Fix Loop (`agents/demo-reviewer.md`)**: Calls a dedicated Visual Reviewer subagent to watch live playback on Desktop (`1440×900`) and Mobile (`390×844`), compare against the real codebase, and iteratively fix defects until it returns `PASS`.

---

## Package Structure

```text
demofy/
├── assets/
│   └── demofy-banner.jpg                           # README hero banner
├── plugin.json                                     # Google Antigravity plugin manifest
├── .claude-plugin/
│   ├── plugin.json                                 # Claude Code plugin manifest
│   └── marketplace.json                            # Claude Marketplace catalog manifest
├── agents/
│   └── demo-reviewer.md                            # Dedicated Watcher & Reviewer subagent
├── commands/
│   └── demofy.md                                   # `/demofy` slash command entrypoint
├── skills/
│   └── building-interactive-demos/
│       ├── SKILL.md                                # Core 7-phase skill instructions
│       ├── references/
│       │   ├── animation-patterns.md               # Streaming, flips, sidebars, waveforms
│       │   ├── agentic-review-loop.md              # Subagent watch-review-fix protocol
│       │   ├── fidelity-checklist.md               # 1:1 visual & mobile scaling audit list
│       │   └── registry-publishing.md              # Publishing guide for all registries
│       ├── resources/
│       │   ├── ScaledDesktopCanvas.tsx             # Drop-in ResizeObserver desktop scaler
│       │   ├── DemoFrame.tsx                       # SaaS bezel + layered shadow frame
│       │   └── demo-stage-machine.ts               # Auto-loop hook with lifecycle guards
│       ├── scripts/
│       │   ├── audit_demo.py                       # Static demo auditor (Python 3)
│       │   └── package_skill.py                    # Manifest validator & ZIP packager
│       └── examples/
│           └── hero-demo-blueprint.md              # Hero + feature section blueprint
├── README.md
└── LICENSE
```

---

## Installation

### Claude Code & Claude Marketplace
```bash
/plugin marketplace add abenezer101/demofy
/plugin install demofy@abenezer101-demofy
```

### Universal Agent Skills CLI (`skills.sh`)
Works across Claude Code, Antigravity, Cursor, Codex, and Windsurf:
```bash
npx skills add abenezer101/demofy
```

### Google Antigravity
Install as a plugin via CLI:
```bash
agy plugin install https://github.com/abenezer101/demofy
```
Or copy manually into your workspace:
- **As a plugin**: copy `demofy/` to `.agents/plugins/demofy/`
- **As a standalone skill**: copy `skills/building-interactive-demos/` to `.agents/skills/building-interactive-demos/`

### Direct ZIP Download
Download `demofy-v1.1.0.zip` from GitHub Releases (or generate it locally with `python skills/building-interactive-demos/scripts/package_skill.py`) and extract into `.agents/plugins/` or `.claude/plugins/`.

---

## Usage

### 1. Trigger with `/demofy`
Use the `/demofy` slash command in Claude Code, Google Antigravity, Cursor, or Codex to invoke the `building-interactive-demos` skill directly:

```text
/demofy build an interactive hero demo for our landing page
/demofy replace the static illustration on /features/flashcards with a live animated demo
/demofy refactor our mobile product demo to use proportional scaling
/demofy audit src/components/hero
```

### 2. Trigger via Natural Language
Because Demofy follows the open Agent Skills specification (progressive disclosure), you can also describe what you want naturally without typing `/demofy`:

- *"Build an auto-playing interactive hero product demo that matches our real dashboard."*
- *"Replace these static feature SVGs with live animated UI demos."*
- *"Fix our mobile product demo so it doesn't collapse or clip on phones."*
- *"Audit our existing product demo for responsive breakpoint leaks or auth calls."*

### 3. What the Agent Does Automatically
Once triggered, your agent runs the full 7-phase workflow end-to-end:
1. **Inspects your real app** (layout shell, navigation, design tokens, icons, and TypeScript schemas).
2. **Scaffolds an isolated demo directory** using `ScaledDesktopCanvas`, `DemoFrame`, and `useDemoStageMachine` with zero auth/network calls and zero viewport breakpoint prefixes (`sm:`, `md:`, `lg:`, etc.).
3. **Builds realistic micro-interactions** (typing, AI streaming, card flips, sidebars) with `IntersectionObserver`, `visibilitychange`, and `prefers-reduced-motion` guards.
4. **Runs `audit_demo.py`** to verify zero static violations.
5. **Spawns the `demo-reviewer` subagent** to watch live playback on Desktop (`1440×900`) and Mobile (`390×844`) and iterate (up to 3 rounds) until it returns `PASS`.

---

## Running the Bundled Scripts

### Static Demo Auditor
```bash
python skills/building-interactive-demos/scripts/audit_demo.py <path-to-demo-dir>
```

### Validate & Package Distributable ZIP
```bash
python skills/building-interactive-demos/scripts/package_skill.py
```

---


## Author

**Abenezer** — [@abenezer101](https://github.com/abenezer101)

[![Listed in ToolIndex](https://toolindex.org/badges/demofy.svg)](https://toolindex.org/tools/demofy/)
## License

MIT — see [LICENSE](./LICENSE).
