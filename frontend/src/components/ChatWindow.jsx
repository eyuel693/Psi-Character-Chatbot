import React, { useState, useRef, useEffect } from "react";

/**
 * Props:
 *  - chatHistory: [{ role: "user"|"assistant", content: "...", timestamp? }]
 *  - onSendMessage(text)
 *  - isSending (optional)
 */
export default function ChatWindow({ chatHistory = [], onSendMessage, isSending = false }) {
  const [input, setInput] = useState("");
  const messagesRef = useRef(null);

  // scroll to bottom when chatHistory changes
  useEffect(() => {
    messagesRef.current?.scrollTo({
      top: messagesRef.current.scrollHeight,
      behavior: "smooth",
    });
  }, [chatHistory, isSending]);

  const submit = async (e) => {
    e?.preventDefault();
    const text = input.trim();
    if (!text) return;
    setInput("");
    try {
      await onSendMessage(text);
    } catch (err) {
      // onSendMessage handles errors; still safe guard
      console.error("send failed", err);
    }
  };

  const formatTimestamp = (ts) => {
    try {
      const d = new Date(ts);
      return d.toLocaleTimeString([], { hour: "2-digit", minute: "2-digit" });
    } catch {
      return "";
    }
  };

  return (
    <div style={{ display: "flex", flexDirection: "column", height: "100%" }}>
      <div
        className="chat-window"
        style={{ flex: 1, display: "flex", flexDirection: "column", gap: 8 }}
      >
        <div
          ref={messagesRef}
          style={{ flex: 1, overflowY: "auto", display: "flex", flexDirection: "column", padding: 8 }}
          aria-live="polite"
        >
          {chatHistory.length === 0 && (
            <div style={{ color: "#94a3b8", textAlign: "center", marginTop: 24 }}>
              Say hello — your Psi character is listening.
            </div>
          )}

          {chatHistory.map((m, idx) => {
            const roleClass = m.role === "user" ? "user" : "assistant";
            return (
              <div key={idx} className={`message-bubble ${roleClass}`} style={{ alignSelf: m.role === "user" ? "flex-end" : "flex-start" }}>
                <div className={`message-content ${roleClass}`} >
                  {m.content}
                </div>
                {m.timestamp && <div className="timestamp" style={{ textAlign: m.role === "user" ? "right" : "left" }}>{formatTimestamp(m.timestamp)}</div>}
              </div>
            );
          })}

          {isSending && (
            <div className="message-bubble assistant" style={{ alignSelf: "flex-start" }}>
              <div className="message-content assistant">typing…</div>
            </div>
          )}
        </div>

        <form onSubmit={submit} className="chat-input-container" aria-label="Send message">
          <input
            className="chat-input"
            value={input}
            onChange={(e) => setInput(e.target.value)}
            placeholder="Type your message..."
            aria-label="Message input"
            onKeyDown={(e) => {
              // send on Enter (no shift)
              if (e.key === "Enter" && !e.shiftKey) {
                e.preventDefault();
                submit();
              }
            }}
          />
          <button type="submit" className="chat-send-btn" aria-label="Send">
            Send
          </button>
        </form>
      </div>
    </div>
  );
}
