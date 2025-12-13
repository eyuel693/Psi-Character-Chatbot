import React, { useState, useEffect } from "react";
import ChatWindow from "../components/ChatWindow";
import PsiSliders from "../components/PsiSliders";
import FFMSliders from "../components/FFMSliders";
import EmotionVisualizer from "../components/EmotionVisualizer";
import { sendChatMessage, updatePsiParams } from "../api/chatAPI";
import "./homePage.css";

// Default Psi parameters
const DEFAULT_PSI = {
  valence: 6,
  arousal: 7,
  selection_threshold: 7,
  resolution_level: 2,
  goal_directedness: 2,
  securing_rate: 4,
};

// Local storage key for persistence
const LOCALSTORAGE_KEY = "psiCharacterBot_v1";

const HomePage = () => {
  const [chatHistory, setChatHistory] = useState([]);
  const [psiParams, setPsiParams] = useState(DEFAULT_PSI);
  const [ffmTraits, setFfmTraits] = useState({});
  const [emotions, setEmotions] = useState({});

  const [isSending, setIsSending] = useState(false);
  const [isUpdating, setIsUpdating] = useState(false);
  const [error, setError] = useState(null);

  // Load Psi and FFM traits from local storage on mount
  useEffect(() => {
    try {
      const saved = localStorage.getItem(LOCALSTORAGE_KEY);
      if (saved) {
        const { psi, ffm } = JSON.parse(saved);
        if (psi) setPsiParams((prev) => ({ ...prev, ...psi }));
        if (ffm) setFfmTraits(ffm);
      }
    } catch (err) {
      console.warn("Failed to load saved parameters:", err);
    }
  }, []);

  // Save Psi and FFM traits to local storage whenever updated
  useEffect(() => {
    try {
      localStorage.setItem(
        LOCALSTORAGE_KEY,
        JSON.stringify({ psi: psiParams, ffm: ffmTraits })
      );
    } catch (err) {
      console.warn("Failed to save parameters:", err);
    }
  }, [psiParams, ffmTraits]);

  // Helper to add timestamps to chat messages
  const withTimestamps = (arr) =>
    arr.map((m) => (m.timestamp ? m : { ...m, timestamp: new Date().toISOString() }));

  // Handle sending a user message
  const handleSendMessage = async (text) => {
    if (!text.trim()) return;
    setError(null);
    setIsSending(true);

    try {
      // Add user message to chat history
      setChatHistory((prev) =>
        withTimestamps([...prev, { role: "user", content: text }])
      );

      // Call backend API
      const response = await sendChatMessage(text, chatHistory, psiParams);

      if (response) {
        if (response.chat_history)
          setChatHistory(withTimestamps(response.chat_history));
        if (response.emotions) setEmotions(response.emotions);
        if (response.ffm_traits) setFfmTraits(response.ffm_traits);
        if (response.psi_params) setPsiParams(response.psi_params);
      }
    } catch (err) {
      console.error(err);
      setError("Failed to send message.");
    } finally {
      setIsSending(false);
    }
  };

  // Local Psi slider update
  const handleLocalPsiUpdate = (newPsi) => {
    setPsiParams((prev) => ({ ...prev, ...newPsi }));
  };

  // Local FFM slider update
  const handleLocalFfmUpdate = (newFfm) => {
    setFfmTraits((prev) => ({ ...prev, ...newFfm }));
  };

  // Apply Psi parameters to backend
  const handleApplyPsi = async () => {
    setError(null);
    setIsUpdating(true);

    try {
      const response = await updatePsiParams(psiParams);
      if (response?.psi_params) setPsiParams(response.psi_params);
    } catch (err) {
      console.error(err);
      setError("Failed to update Psi parameters.");
    } finally {
      setIsUpdating(false);
    }
  };

  // Reset Psi and FFM traits to defaults
  const handleResetPsi = async () => {
    setPsiParams(DEFAULT_PSI);
    setFfmTraits({});
    localStorage.setItem(
      LOCALSTORAGE_KEY,
      JSON.stringify({ psi: DEFAULT_PSI, ffm: {} })
    );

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
      {/* LEFT PANEL — Psi Sliders */}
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

      {/* CENTER PANEL — Chat */}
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

      {/* RIGHT PANEL — Emotions + FFM Sliders */}
      <div className="right-panel">
        <h2>Emotions</h2>
        <EmotionVisualizer emotions={emotions} ffmTraits={ffmTraits} />

        <h2>Big Five Traits</h2>
        <FFMSliders ffmTraits={ffmTraits} onUpdate={handleLocalFfmUpdate} />
      </div>
    </div>
  );
};

export default HomePage;
