import { useEffect, useRef, useState } from "react";

const API_URL = "http://127.0.0.1:8000/chat";

export default function App() {
  const [messages, setMessages] = useState([
    {
      id: 1,
      role: "assistant",
      text: "Hello! Welcome to Customer Support AI. How can I help you today?",
    },
  ]);
  const [input, setInput] = useState("");
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState("");
  const [lastDetails, setLastDetails] = useState(null);
  const bottomRef = useRef(null);

  useEffect(() => {
    bottomRef.current?.scrollIntoView({ behavior: "smooth" });
  }, [messages, loading]);

  async function sendMessage(event) {
    event.preventDefault();
    const message = input.trim();
    if (!message || loading) return;

    setMessages((current) => [
      ...current,
      { id: Date.now(), role: "user", text: message },
    ]);
    setInput("");
    setError("");
    setLastDetails(null);
    setLoading(true);

    try {
      const response = await fetch(API_URL, {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ message }),
      });

      const data = await response.json();
      if (!response.ok) {
        const detail =
          typeof data.detail === "string"
            ? data.detail
            : "The request could not be processed. Please check the message and try again.";
        throw new Error(detail);
      }

      setMessages((current) => [
        ...current,
        { id: Date.now() + 1, role: "assistant", text: data.reply },
      ]);
      setLastDetails({ category: data.category, policy: data.policy });
    } catch (err) {
      setError(
        err.message === "Failed to fetch"
          ? "Cannot connect to the backend. Make sure FastAPI is running at http://127.0.0.1:8000."
          : err.message
      );
    } finally {
      setLoading(false);
    }
  }

  return (
    <main className="page-shell">
      <section className="chat-card" aria-label="Customer support chat">
        <header className="chat-header">
          <div className="brand-mark" aria-hidden="true">✦</div>
          <div className="brand-copy">
            <h1>Customer Support AI</h1>
            <p><span className="status-dot" /> AI support assistant</p>
          </div>
          <span className="header-tag">SUPPORT</span>
        </header>

        <div className="welcome-strip">
          <strong>How can we help?</strong>
          <span>Send a message and our AI assistant will guide you.</span>
        </div>

        <section className="messages" aria-live="polite">
          {messages.map((message) => (
            <div className={`message-row ${message.role}`} key={message.id}>
              {message.role === "assistant" && (
                <div className="avatar" aria-hidden="true">✦</div>
              )}
              <div className="message-content">
                <span className="message-author">
                  {message.role === "assistant" ? "Support assistant" : "You"}
                </span>
                <div className="bubble">{message.text}</div>
              </div>
            </div>
          ))}

          {loading && (
            <div className="message-row assistant">
              <div className="avatar" aria-hidden="true">✦</div>
              <div className="message-content">
                <span className="message-author">Support assistant</span>
                <div className="bubble typing">Thinking<span>.</span><span>.</span><span>.</span></div>
              </div>
            </div>
          )}
          <div ref={bottomRef} />
        </section>

        {error && <div className="error-message" role="alert">{error}</div>}

        {lastDetails && (
          <details className="response-details">
            <summary>View response details</summary>
            <p><strong>Category:</strong> {lastDetails.category || "Not provided"}</p>
            <p><strong>Policy:</strong> {lastDetails.policy || "No policy text returned."}</p>
          </details>
        )}

        <form className="composer" onSubmit={sendMessage}>
          <label className="sr-only" htmlFor="message-input">Your message</label>
          <input
            id="message-input"
            value={input}
            onChange={(event) => setInput(event.target.value)}
            placeholder="Write your message here..."
            disabled={loading}
            autoComplete="off"
          />
          <button type="submit" disabled={loading || !input.trim()}>
            {loading ? "Sending..." : "Send"}
            <span aria-hidden="true">➜</span>
          </button>
        </form>
        <footer className="chat-footer">
          Please avoid sharing passwords or sensitive personal information.
        </footer>
      </section>
      <p className="page-caption">Powered by your Customer Support AI backend</p>
    </main>
  );
}
