import React from "react";

/**
 * Props:
 *  - psiParams: object of keys -> number
 *  - onUpdate: function({ key: value }) called when a slider changes
 *
 * This component only updates local psi values via onUpdate.
 * The parent (HomePage) manages Apply/Reset behaviour.
 */
export default function PsiSliders({ psiParams = {}, onUpdate }) {
  const labels = {
    valence: "Valence",
    arousal: "Arousal",
    selection_threshold: "Selection Threshold",
    resolution_level: "Resolution Level",
    goal_directedness: "Goal-Directedness",
    securing_rate: "Securing Rate",
  };

  const handleChange = (key, e) => {
    const value = Number(e.target.value);
    onUpdate({ [key]: value });
  };

  return (
    <div style={{ display: "flex", flexDirection: "column", gap: 12 }}>
      {Object.keys(labels).map((k) => (
        <div key={k} className="slider-group" style={{ display: "flex", flexDirection: "column", gap: 6 }}>
          <label className="slider-label" htmlFor={`psi-${k}`}>
            {labels[k]}: <strong>{psiParams[k]}</strong>
          </label>
          <input
            id={`psi-${k}`}
            className="slider"
            type="range"
            min="1"
            max="10"
            step="1"
            value={psiParams[k]}
            onChange={(e) => handleChange(k, e)}
            aria-label={labels[k]}
          />
        </div>
      ))}
    </div>
  );
}
