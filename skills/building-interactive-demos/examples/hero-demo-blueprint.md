# Example Blueprint: Multi-View SaaS Hero + Feature Section Demos

This example shows how to structure a flagship SaaS hero demo and matching `/features/[slug]` demos using `ScaledDesktopCanvas`, `DemoFrame`, and `useDemoStageMachine`.

## 1. Stage Configuration (`HeroProductDemo.tsx`)

```tsx
const HERO_STAGES = [
  { id: "overview",   label: "Dashboard",   durationMs: 3200 },
  { id: "workflow",   label: "Live Capture", durationMs: 6500 },
  { id: "flashcards", label: "Flashcards",  durationMs: 7500 },
  { id: "quiz",       label: "Quizzes",     durationMs: 9500 },
  { id: "ai-chat",    label: "AI Copilot",  durationMs: 12500 },
] as const;
```

## 2. Hero Composition (`HeroSection.tsx`)

```tsx
<section className="mx-auto max-w-6xl px-4 pt-20 pb-16">
  <div className="mx-auto max-w-3xl text-center">
    <h1>Show the real product, alive.</h1>
  </div>

  <div className="mt-10 w-full">
    <DemoFrame showGlow brandRgb="124, 58, 237">
      <ScaledDesktopCanvas baseWidth={1200} baseHeight={675}>
        <HeroProductDemo />
      </ScaledDesktopCanvas>
    </DemoFrame>
  </div>
</section>
```

## 3. Feature Section Composition (`FeaturePage.tsx`)

Notice three key differences on feature pages:
1. `noShadow showGlow={false}` keeps repeated demos clean.
2. `lg:items-start` aligns marketing copy to the **top** of the demo.
3. The demo is locked to that feature's workflow instead of cycling through the entire app.

```tsx
<div className="grid grid-cols-1 gap-10 lg:grid-cols-12 lg:items-start">
  <div className="lg:col-span-5">
    <h2 className="text-2xl font-semibold">Instant AI Explanations</h2>
    <p className="mt-3 text-slate-600">
      Miss a question and open the contextual AI sidebar without losing your place.
    </p>
  </div>

  <div className="lg:col-span-7">
    <DemoFrame noShadow showGlow={false}>
      <ScaledDesktopCanvas baseWidth={980} baseHeight={612}>
        <FeatureDemo feature="quiz-with-ai-sidebar" />
      </ScaledDesktopCanvas>
    </DemoFrame>
  </div>
</div>
```
