import React, { useState, useEffect } from "react";
import ChatWindow from "../components/ChatWindow";
import PsiSliders from "../components/PsiSliders";
import EmotionVisualizer from "../components/EmotionVisualizer";
import { sendChatMessage, updatePsiParams } from "../api/chatAPI";
import "./homePage.css";

// Default Psi baseline
const DEFAULT_PSI = {
  valence: 6,
  arousal: 7,
  selection_threshold: 7,
  resolution_level: 2,
  goal_directedness: 2,
  securing_rate: 4,
};

const LOCALSTORAGE_KEY = "psiParams_v1";

const HomePage = () => {
  const [chatHistory, setChatHistory] = useState([]);
  const [psiParams, setPsiParams] = useState(DEFAULT_PSI);
  const [emotions, setEmotions] = useState({});
  const [ffmTraits, setFfmTraits] = useState({});

  const [isSending, setIsSending] = useState(false);
  const [isUpdating, setIsUpdating] = useState(false);
  const [error, setError] = useState(null);

  // Load Psi params from browser storage
  useEffect(() => {
    try {
      const saved = localStorage.getItem(LOCALSTORAGE_KEY);
      if (saved) {
        setPsiParams((prev) => ({ ...prev, ...JSON.parse(saved) }));
      }
    } catch (err) {
      console.warn("Cannot read Psi params from storage:", err);
    }
  }, []);

  // Save Psi params whenever changed
  useEffect(() => {
    try {
      localStorage.setItem(LOCALSTORAGE_KEY, JSON.stringify(psiParams));
    } catch (err) {
      console.warn("Cannot save Psi params:", err);
    }
  }, [psiParams]);

  // Timestamp helper
  const withTimestamps = (arr) =>
    arr.map((m) =>
      m.timestamp ? m : { ...m, timestamp: new Date().toISOString() }
    );

  // USER sends a message
  const handleSendMessage = async (text) => {
    if (!text.trim()) return;
    setError(null);
    setIsSending(true);

    try {
      setChatHistory((prev) =>
        withTimestamps([...prev, { role: "user", content: text }])
      );

      const response = await sendChatMessage(text, chatHistory, psiParams);

      if (response) {
        if (response.chat_history) {
          setChatHistory(withTimestamps(response.chat_history));
        }
        if (response.emotions) setEmotions(response.emotions);
        if (response.ffm_traits) setFfmTraits(response.ffm_traits);
        if (response.psi_params) setPsiParams(response.psi_params); // sync back if model modified them
      }
    } catch (err) {
      console.error(err);
      setError("Failed to send message.");
    } finally {
      setIsSending(false);
    }
  };

  // PSI slider updates (LOCAL ONLY)
  const handleLocalPsiUpdate = (newPsi) => {
    setPsiParams((prev) => ({ ...prev, ...newPsi }));
  };

  // APPLY button — sends PSI to backend
  const handleApplyPsi = async () => {
    setError(null);
    setIsUpdating(true);

    try {
      const response = await updatePsiParams(psiParams);
      if (response?.psi_params) {
        setPsiParams(response.psi_params);
      }
    } catch (err) {
      console.error(err);
      setError("Failed to update Psi parameters.");
    } finally {
      setIsUpdating(false);
    }
  };

  // RESET button
  const handleResetPsi = async () => {
    setPsiParams(DEFAULT_PSI);
    localStorage.setItem(LOCALSTORAGE_KEY, JSON.stringify(DEFAULT_PSI));

    setIsUpdating(true);
    try {
      await updatePsiParams(DEFAULT_PSI);
    } catch (err) {
      console.error(err);
      setError("Failed to reset Psi parameters.");
    } finally {
      setIsUpdating(false);
    }
  };

  return (
    <div className="layout-container">
      {/* LEFT PANEL — PSI */}
      <div className="left-panel">
        <div className="panel-header">
          <h2>Psi Parameters</h2>
          <div className="status-row">
            {isUpdating && <span className="status">Updating…</span>}
            {error && <span className="error">{error}</span>}
          </div>
        </div>

        <PsiSliders psiParams={psiParams} onUpdate={handleLocalPsiUpdate} />

        <div className="left-actions">
          <button className="btn apply-btn" onClick={handleApplyPsi}>
            Apply PSI
          </button>

          <button className="btn" onClick={handleResetPsi} disabled={isUpdating}>
            Reset Psi
          </button>
        </div>
      </div>

      {/* CENTER — CHAT */}
      <div className="center-panel">
        <div className="panel-header">
          <h1>Psi Character Bot</h1>
          <div className="status-row">
            {isSending && <span className="status">Sending…</span>}
          </div>
        </div>

        <ChatWindow
          chatHistory={chatHistory}
          onSendMessage={handleSendMessage}
          isSending={isSending}
        />
      </div>

      {/* RIGHT — EMOTIONS */}
      <div className="right-panel">
        <h2>Emotions & Big Five</h2>
        <EmotionVisualizer emotions={emotions} ffmTraits={ffmTraits} />
      </div>
    </div>
  );
};

export default HomePage;
