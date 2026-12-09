# Animation & Micro-Interaction Patterns

Use these deterministic, low-overhead patterns to make product demos feel genuinely alive without external video files or heavy animation runtimes.

## 1. Pure Opacity Crossfade Between Views

Never use vertical translate slides (`translate-y-4`) when switching full app views—they feel like PowerPoint slides rather than an SPA. Use pure opacity crossfades:

```tsx
<div
  key={activeStage.id}
  className="h-full w-full animate-[demoFadeIn_320ms_ease-out_forwards]"
>
  {renderStage(activeStage.id)}
</div>
```

```css
@keyframes demoFadeIn {
  from { opacity: 0; }
  to { opacity: 1; }
}
```

---

## 2. Deterministic AI Chat Streaming (Typing + Word-by-Word Reply)

Drive AI chat demos from elapsed milliseconds (`elapsedMs`) rather than nested `setTimeout` chains so pausing, tab switching, and reduced-motion stay 100% deterministic.

### Recommended Timeline (12,500ms total)
| Window (ms) | Visual State |
| :--- | :--- |
| `0 – 800` | Empty composer focused, subtle blinking cursor |
| `800 – 2600` | User prompt typed character-by-character into input box |
| `2600 – 3000` | User bubble appears; input clears; send button flashes |
| `3000 – 4100` | AI thinking state (3-dot pulse or subtle shimmer next to brand icon) |
| `4100 – 9800` | AI response streams word-by-word (`words.slice(0, visibleCount).join(" ")`) |
| `9800 – 12500` | Final state with citation pills / action buttons visible for reading |

---

## 3. Contextual AI Sidebar Pop-Up Pattern

When demonstrating an in-app AI copilot or contextual helper:
1. Start with the primary workspace occupying 100% width (e.g., a quiz question or document).
2. Perform a meaningful user action (e.g., selecting an incorrect quiz option so red/green feedback highlights appear).
3. Trigger a subtle highlight/click pulse on the "Ask AI" / "Explain" button (`t = 3200ms`).
4. Smoothly open the right-hand AI sidebar (`w-[340px]` sliding/fading in) while the main workspace gracefully narrows.
5. Stream a concise, context-aware explanation referencing the exact item on screen.

---

## 4. 3D Flip Cards (Flashcards / Before-After Cards)

Use GPU-composited `rotateY(180deg)` with `backface-visibility: hidden`:
- **0–1800ms**: Show card front (question / prompt).
- **1800–2400ms**: Flip smoothly (`duration-500`) to reveal the back (answer + explanation).
- **2400–4000ms**: Highlight the primary rating/action button (e.g., "Good" / "Mastered") and transition to card 2.
- Keep card count to **2 cards** in a loop—enough to show progression without boring the viewer.

---

## 5. Live Audio / Metrics / Waveform Simulation

For recording, analytics, or live telemetry views:
- Drive bar heights using deterministic trigonometry (`Math.sin(tick * 0.25 + idx * 0.7)`) rather than `Math.random()` so SSR/hydration never mismatches and motion looks organic.
- Increment a formatted timer (`00:14`, `00:15`...) and reveal live transcript lines every `1.8s` with a gentle opacity fade.

---

## 6. Performance & Accessibility Guards

Always wrap timers and animations with three guards:
1. **Viewport Gating**: `IntersectionObserver` (`threshold: 0.15`) pauses the loop when off-screen.
2. **Tab Visibility**: `document.addEventListener("visibilitychange", ...)` pauses when the user switches tabs.
3. **Reduced Motion**: `window.matchMedia("(prefers-reduced-motion: reduce)")` freezes the demo on the most informative settled frame (e.g., completed AI response or populated dashboard) with zero auto-cycling.
