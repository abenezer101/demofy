"use client";

import React from "react";

interface DemoFrameProps {
  children: React.ReactNode;
  className?: string;
  /** Render subtle ambient brand glow behind the hero frame (disable on secondary sections). */
  showGlow?: boolean;
  /** Disable outer drop shadow for clean, border-only secondary feature demos. */
  noShadow?: boolean;
  /** Optional RGB tuple for the brand glow & shadow tint, e.g. "124, 58, 237". */
  brandRgb?: string;
}

/**
 * Standardized SaaS presentation frame for interactive product demos.
 * - Hero usage: <DemoFrame showGlow><HeroDemo /></DemoFrame>
 * - Feature section usage: <DemoFrame noShadow showGlow={false}><FeatureDemo /></DemoFrame>
 */
export function DemoFrame({
  children,
  className = "",
  showGlow = true,
  noShadow = false,
  brandRgb = "124, 58, 237",
}: DemoFrameProps) {
  const shadowStyle = noShadow
    ? undefined
    : {
        boxShadow: [
          `0 -12px 40px -12px rgba(${brandRgb}, 0.14)`,
          `0 24px 64px -16px rgba(15, 23, 42, 0.22)`,
          `0 36px 88px -20px rgba(${brandRgb}, 0.20)`,
        ].join(", "),
      };

  return (
    <div className={`relative w-full ${className}`}>
      {showGlow && !noShadow && (
        <div
          aria-hidden="true"
          className="pointer-events-none absolute -inset-4 -z-10 rounded-[28px] opacity-60 blur-2xl"
          style={{
            background: `radial-gradient(60% 50% at 50% 50%, rgba(${brandRgb}, 0.22), transparent 75%)`,
          }}
        />
      )}

      <div
        style={shadowStyle}
        className="relative w-full overflow-hidden rounded-2xl border border-slate-200/80 bg-white ring-1 ring-slate-900/5"
      >
        {children}
      </div>
    </div>
  );
}
