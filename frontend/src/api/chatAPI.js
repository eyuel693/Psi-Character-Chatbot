import axios from "axios";

const API_BASE = "/api"; // vite proxy -> http://localhost:5000/api

export async function sendChatMessage(userInput, chatHistory = [], psiParams = {}) {
  try {
    const response = await axios.post(`${API_BASE}/chat`, {
      user_input: userInput,
      chat_history: chatHistory,
      psi_params: psiParams,
    });
    return response.data;
  } catch (err) {
    console.error("sendChatMessage error:", err?.response?.data || err.message || err);
    return null;
  }
}

export async function updatePsiParams(psiParams = {}) {
  try {
    const response = await axios.post(`${API_BASE}/update_psi`, {
      psi_params: psiParams,
    });
    return response.data;
  } catch (err) {
    console.error("updatePsiParams error:", err?.response?.data || err.message || err);
    return null;
  }
}
