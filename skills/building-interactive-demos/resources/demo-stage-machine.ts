"use client";

import { useEffect, useRef, useState } from "react";

export interface DemoStage<T extends string = string> {
  id: T;
  label: string;
  /** Duration in milliseconds before automatically advancing to the next stage. */
  durationMs: number;
}

interface UseDemoStageMachineOptions<T extends string> {
  stages: readonly DemoStage<T>[];
  /** Optional stage index to freeze on when prefers-reduced-motion is active. */
  reducedMotionStageIndex?: number;
}

/**
 * Deterministic auto-playing stage controller for interactive product demos.
 * Automatically pauses when scrolled out of view (IntersectionObserver),
 * when the browser tab is hidden (visibilitychange), or when
 * prefers-reduced-motion: reduce is enabled.
 */
export function useDemoStageMachine<T extends string>({
  stages,
  reducedMotionStageIndex = 0,
}: UseDemoStageMachineOptions<T>) {
  const containerRef = useRef<HTMLDivElement>(null);
  const [stageIndex, setStageIndex] = useState(0);
  const [isVisible, setIsVisible] = useState(true);
  const [isTabActive, setIsTabActive] = useState(true);
  const [prefersReducedMotion, setPrefersReducedMotion] = useState(false);

  useEffect(() => {
    const media = window.matchMedia("(prefers-reduced-motion: reduce)");
    const sync = () => setPrefersReducedMotion(media.matches);
    sync();
    media.addEventListener("change", sync);
    return () => media.removeEventListener("change", sync);
  }, []);

  useEffect(() => {
    const onVisibilityChange = () => {
      setIsTabActive(document.visibilityState === "visible");
    };
    onVisibilityChange();
    document.addEventListener("visibilitychange", onVisibilityChange);
    return () =>
      document.removeEventListener("visibilitychange", onVisibilityChange);
  }, []);

  useEffect(() => {
    const el = containerRef.current;
    if (!el || typeof IntersectionObserver === "undefined") return;

    const observer = new IntersectionObserver(
      (entries) => {
        const entry = entries[0];
        if (entry) setIsVisible(entry.isIntersecting);
      },
      { threshold: 0.15 }
    );

    observer.observe(el);
    return () => observer.disconnect();
  }, []);

  const isRunning = isVisible && isTabActive && !prefersReducedMotion;
  const activeIndex = prefersReducedMotion
    ? Math.min(reducedMotionStageIndex, stages.length - 1)
    : stageIndex;
  const activeStage = stages[activeIndex] ?? stages[0];

  useEffect(() => {
    if (!isRunning || stages.length <= 1) return;

    const timer = window.setTimeout(() => {
      setStageIndex((prev) => (prev + 1) % stages.length);
    }, activeStage.durationMs);

    return () => window.clearTimeout(timer);
  }, [isRunning, activeStage, stages.length]);

  return {
    containerRef,
    activeStage,
    activeIndex,
    isRunning,
    prefersReducedMotion,
    jumpToStage: (index: number) => {
      if (index >= 0 && index < stages.length) {
        setStageIndex(index);
      }
    },
  };
}
