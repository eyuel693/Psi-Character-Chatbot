import React from "react";

export default function FfmSliders({ ffmTraits = {}, onUpdate }) {
  const labels = {
    openness: "Openness",
    conscientiousness: "Conscientiousness",
    extraversion: "Extraversion",
    agreeableness: "Agreeableness",
    neuroticism: "Neuroticism",
  };

  const handleChange = (key, e) => {
    onUpdate({ [key]: Number(e.target.value) });
  };

  return (
    <div style={{ display: "flex", flexDirection: "column", gap: 12 }}>
      {Object.keys(labels).map((k) => (
        <div key={k} className="slider-group">
          <label htmlFor={`ffm-${k}`}>
            {labels[k]}: <strong>{ffmTraits[k]}</strong>
          </label>
          <input
            id={`ffm-${k}`}
            type="range"
            min="1"
            max="10"
            step="1"
            value={ffmTraits[k]}
            onChange={(e) => handleChange(k, e)}
          />
        </div>
      ))}
    </div>
  );
}
