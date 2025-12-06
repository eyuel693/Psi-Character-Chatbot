import React from "react";

export default function EmotionVisualizer({ emotions = {}, ffmTraits = {} }) {
  return (
    <div className="emotion-visualizer">
      <h3>Emotions</h3>
      <div>
        <p>Anger: {emotions.anger ?? "-"}/5</p>
        <p>Sadness: {emotions.sadness ?? "-"}/5</p>
      </div>
      <h3>Personality (FFM)</h3>
      <div>
        {Object.entries(ffmTraits).length ? (
          Object.entries(ffmTraits).map(([k,v]) => <p key={k}>{k}: {v}/10</p>)
        ) : <p>-</p>}
      </div>
    </div>
  );
}
