# 1:1 Codebase Fidelity & Mobile Scaling Checklist

Use this checklist during **Phase 1 (Inspection)** and **Phase 7 (Review)** to guarantee the demo looks indistinguishable from the real product.

## 1. Visual Chrome & Design Tokens
- [ ] **Brand Logo**: Exact SVG/image asset, no unintended background boxes, accurate sizing.
- [ ] **Sidebar**: Matches real width, item order, icons, active state highlight, and footer profile/plan badge.
- [ ] **Color Palette**: Exact CSS variables or hex tokens from the project's theme (light/dark surfaces, muted borders, brand accents).
- [ ] **Typography**: Same font family, heading weights, tabular numerals (`tabular-nums`) for timers and KPIs.
- [ ] **Shadows & Borders**: Hero uses `DemoFrame` layered shadow; feature-section demos use clean border-only framing (`noShadow`).

## 2. Mobile Proportional Scaling Integrity
- [ ] Wrapped in `ScaledDesktopCanvas` with fixed `baseWidth` and `baseHeight` (e.g., `1200×675` or `980×612`).
- [ ] **Zero viewport media queries** (`sm:`, `md:`, `lg:`, `xl:`, `2xl:`) inside any demo component.
- [ ] **Zero leaked breakpoints** in reused child components imported from the main app (check every imported card, chart, badge, and header!).
- [ ] Container never causes horizontal document overflow (`overflow-x-hidden` on outer wrapper; no raw `w-screen` inside padded sections).
- [ ] Initial render computes scale synchronously or avoids flashing an unscaled 1200px box on mobile before `ResizeObserver` fires.

## 3. Isolation & Safety
- [ ] Zero auth hooks (`useUser`, `useAuth`, `useSession`, `getServerSession`).
- [ ] Zero network requests (`fetch`, `axios`, `useSWR`, `useQuery`, Supabase/Firebase clients).
- [ ] Zero real customer emails, tokens, API keys, or production IDs in `demoData.ts`.
- [ ] Pure deterministic rendering (no `Math.random()` or `Date.now()` during SSR render path).

## 4. Playback & UX Polish
- [ ] Auto-plays smoothly in an infinite loop without requiring user clicks to start.
- [ ] Per-stage timing gives viewers enough time to read dense views (AI chat, multi-step quizzes) without dragging on simple overview views.
- [ ] Pauses cleanly when scrolled off-screen (`IntersectionObserver`) or when tab is inactive (`visibilitychange`).
- [ ] Freezes on the clearest settled frame when `prefers-reduced-motion: reduce` is enabled.
- [ ] Two-column feature sections align marketing copy to the **top** (`items-start`) of the demo.
