"use client";

import "./quiet-intelligence.css";

export type QuietIntelligenceState = "idle" | "listening" | "dictating" | "processing" | "speaking" | "warning" | "locked";

export function QuietIntelligenceVisual({ state }: { state: QuietIntelligenceState }) {
  return <span aria-hidden="true" className={`quiet-mark quiet-mark-${state}`} data-state={state}>
    <i className="quiet-mark-arc" />
    <i className="quiet-mark-peak" />
    <i className="quiet-mark-cyan-edge" />
    <i className="quiet-mark-travel" />
  </span>;
}
