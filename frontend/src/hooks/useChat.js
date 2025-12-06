import { useState, useEffect, useCallback } from "react";

const STORAGE_KEY = "psi_chat_history_v1";
const PSI_KEY = "psi_params_v1";

export function useChat(defaultPsi, initialHistory = []) {
  const [chatHistory, setChatHistory] = useState(() => {
    try {
      const raw = localStorage.getItem(STORAGE_KEY);
      return raw ? JSON.parse(raw) : initialHistory;
    } catch {
      return initialHistory;
    }
  });

  const [psiParams, setPsiParams] = useState(() => {
    try {
      const raw = localStorage.getItem(PSI_KEY);
      return raw ? JSON.parse(raw) : defaultPsi;
    } catch {
      return defaultPsi;
    }
  });

  useEffect(() => {
    try { localStorage.setItem(STORAGE_KEY, JSON.stringify(chatHistory)); } catch {}
  }, [chatHistory]);

  useEffect(() => {
    try { localStorage.setItem(PSI_KEY, JSON.stringify(psiParams)); } catch {}
  }, [psiParams]);

  const pushUserMessage = useCallback((text) => {
    setChatHistory((h) => [...h, { role: "user", content: text }]);
  }, []);

  const pushBotMessage = useCallback((text) => {
    setChatHistory((h) => [...h, { role: "assistant", content: text }]);
  }, []);

  const clearHistory = useCallback(() => {
    setChatHistory([]);
  }, []);

  return { chatHistory, setChatHistory, psiParams, setPsiParams, pushUserMessage, pushBotMessage, clearHistory };
}
