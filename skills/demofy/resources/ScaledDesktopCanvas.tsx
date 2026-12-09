"use client";

import React, { useEffect, useLayoutEffect, useRef, useState } from "react";

interface ScaledDesktopCanvasProps {
  /** Fixed logical desktop width in pixels (e.g. 1200 for hero, 980 for feature sections). */
  baseWidth?: number;
  /** Fixed logical desktop height in pixels (e.g. 675 for 16:9, 612 for 16:10). */
  baseHeight?: number;
  className?: string;
  children: React.ReactNode;
}

const useIsomorphicLayoutEffect =
  typeof window !== "undefined" ? useLayoutEffect : useEffect;

/**
 * Renders an interactive product demo at a fixed desktop resolution and
 * proportionally scales it down via CSS transform to fit any container width.
 *
 * IMPORTANT: Never use viewport breakpoint classes (sm:, md:, lg:, xl:) inside
 * children rendered within this canvas. Viewport media queries respond to the
 * browser window width, not the logical canvas width, which breaks mobile scaling.
 */
export function ScaledDesktopCanvas({
  baseWidth = 1200,
  baseHeight = 675,
  className = "",
  children,
}: ScaledDesktopCanvasProps) {
  const containerRef = useRef<HTMLDivElement>(null);
  const [scale, setScale] = useState<number>(1);
  const [measured, setMeasured] = useState<boolean>(false);

  useIsomorphicLayoutEffect(() => {
    const el = containerRef.current;
    if (!el) return;

    const updateScale = (width: number) => {
      if (width > 0) {
        setScale(width / baseWidth);
        setMeasured(true);
      }
    };

    updateScale(el.getBoundingClientRect().width);

    const observer = new ResizeObserver((entries) => {
      for (const entry of entries) {
        updateScale(entry.contentRect.width);
      }
    });

    observer.observe(el);
    return () => observer.disconnect();
  }, [baseWidth]);

  const scaledHeight = Math.round(baseHeight * scale);

  return (
    <div
      ref={containerRef}
      className={`relative w-full overflow-hidden ${className}`}
      style={{
        height: measured ? `${scaledHeight}px` : undefined,
        aspectRatio: measured ? undefined : `${baseWidth} / ${baseHeight}`,
      }}
    >
      <div
        style={{
          width: `${baseWidth}px`,
          height: `${baseHeight}px`,
          transform: `scale(${scale})`,
          transformOrigin: "top left",
          willChange: "transform",
        }}
        className="absolute top-0 left-0 select-none"
      >
        {children}
      </div>
    </div>
  );
}
