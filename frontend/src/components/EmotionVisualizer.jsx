import React from "react";
import "./styles/EmotionVisualizer.css"; 
const EmotionVisualizer = ({ emotions = {}, ffmTraits = {} }) => {
  const renderBars = (data) => {
    return Object.entries(data).map(([key, value]) => (
      <div key={key} className="ev-bar-container">
        <div className="ev-bar-label">{key}</div>
        <div className="ev-bar">
          <div
            className="ev-bar-fill"
            style={{ width: `${(value / 10) * 100}%` }}
          >
            <span className="ev-bar-value">{value}</span>
          </div>
        </div>
      </div>
    ));
  };

  return (
    <div className="emotion-visualizer">
      {/* Emotions Section */}
      <div className="ev-section">
        <h3>Emotions</h3>
        {Object.keys(emotions).length > 0 ? (
          renderBars(emotions)
        ) : (
          <p>No emotion data yet</p>
        )}
      </div>

      {/* Big Five Traits Section */}
      <div className="ev-section">
        <h3>Big Five Traits</h3>
        {Object.keys(ffmTraits).length > 0 ? (
          renderBars(ffmTraits)
        ) : (
          <p>No FFM data yet</p>
        )}
      </div>
    </div>
  );
};

export default EmotionVisualizer;
