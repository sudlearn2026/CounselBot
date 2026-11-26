
"use client";

import { useState } from "react";
import ReactMarkdown from "react-markdown";

type User = {
  username: string;
  role: string;
  matters?: string[];
};

type Source = {
  title?: string;
  source_document?: string;
  doc_id?: string;
  content?: string;
  text?: string;
};

type Message = {
  role: "user" | "assistant";
  content: string;
  sources?: Source[];
  sql?: string;
  record_count?: number;
};

const API_URL = "http://127.0.0.1:8000";

const documentSuggestions = [
  "What approvals are required for gifts to government officials?",
  "Summarize the key risks in Project Falcon.",
  "What policies govern conflicts of interest?",
];

const sqlSuggestions = [
  "Show all contracts expiring in the next 90 days",
  "How many litigation cases are currently active?",
  "Show contracts with a value greater than 10 million",
];

export default function Home() {
  const [username, setUsername] = useState("");
  const [password, setPassword] = useState("");
  const [loginLoading, setLoginLoading] = useState(false);
  const [loginError, setLoginError] = useState("");

  const [currentUser, setCurrentUser] = useState<User | null>(null);
  const [token, setToken] = useState("");

  const [activeMode, setActiveMode] = useState("");
  const [question, setQuestion] = useState("");
  const [messages, setMessages] = useState<Message[]>([]);
  const [chatLoading, setChatLoading] = useState(false);
  const [chatError, setChatError] = useState("");

  async function handleLogin(e: React.FormEvent) {
    e.preventDefault();
    setLoginError("");
    setLoginLoading(true);

    try {
      const formData = new URLSearchParams();
      formData.append("username", username);
      formData.append("password", password);

      const response = await fetch(`${API_URL}/auth/login`, {
        method: "POST",
        headers: {
          "Content-Type": "application/x-www-form-urlencoded",
        },
        body: formData,
      });

      const data = await response.json();

      if (!response.ok) {
        throw new Error(data.detail || "Invalid username or password.");
      }

      const accessToken = data.access_token;
      const user = data.user;

      localStorage.setItem("counselbot_token", accessToken);
      localStorage.setItem("counselbot_user", JSON.stringify(user));

      setToken(accessToken);
      setCurrentUser(user);
      setActiveMode("");
    } catch (error) {
      setLoginError(
        error instanceof Error ? error.message : "Login failed."
      );
    } finally {
      setLoginLoading(false);
    }
  }

  function handleLogout() {
    localStorage.removeItem("counselbot_token");
    localStorage.removeItem("counselbot_user");

    setCurrentUser(null);
    setToken("");
    setActiveMode("");
    setMessages([]);
    setQuestion("");
    setPassword("");
    setLoginError("");
    setChatError("");
  }

  function selectSuggestion(text: string) {
    setQuestion(text);
  }

  async function handleSendQuestion(text?: string) {
    const finalQuestion = (text ?? question).trim();

    if (!finalQuestion || !token) return;

    const userMessage: Message = {
      role: "user",
      content: finalQuestion,
    };

    setMessages((previous) => [...previous, userMessage]);
    setQuestion("");
    setChatError("");
    setChatLoading(true);

    try {
      const endpoint =
        activeMode === "sql"
          ? `${API_URL}/sql/ask`
          : `${API_URL}/documents/ask`;

      const response = await fetch(endpoint, {
        method: "POST",
        headers: {
          "Content-Type": "application/json",
          Authorization: `Bearer ${token}`,
        },
        body: JSON.stringify({ question: finalQuestion }),
      });

      const data = await response.json();

      if (!response.ok) {
        throw new Error(data.detail || "Unable to get an answer.");
      }

      const assistantMessage: Message = {
        role: "assistant",
        content: data.answer || "No answer was returned.",
        sources: data.sources || [],
        sql: data.sql,
        record_count: data.record_count,
      };

      setMessages((previous) => [...previous, assistantMessage]);
    } catch (error) {
      setChatError(
        error instanceof Error ? error.message : "Something went wrong."
      );
    } finally {
      setChatLoading(false);
    }
  }

  function normalizeMarkdown(text: string) {
    return text.replace(/\\([\\`*_{}\[\]()#+\-.!>])/g, "$1");
  }

  /* ---------------- Q&A SCREEN ---------------- */

  if (currentUser && (activeMode === "documents" || activeMode === "sql")) {
    const isSQL = activeMode === "sql";
    const currentSuggestions = isSQL ? sqlSuggestions : documentSuggestions;

    return (
      <main className="chat-page">
        <header className="chat-header">
          <button
            className="back-button"
            onClick={() => {
              setActiveMode("");
              setMessages([]);
              setQuestion("");
              setChatError("");
            }}
          >
            ← Back to Dashboard
          </button>

          <div className="chat-header-title">
            <h1>{isSQL ? "SQL Q&A" : "Document Q&A"}</h1>
            <p>
              {isSQL
                ? "Ask questions about contracts and litigation data"
                : "Ask questions about legal policies and documents"}
            </p>
          </div>

          <div className="chat-user-info">
            <span>{currentUser.username}</span>
            <button onClick={handleLogout}>Logout</button>
          </div>
        </header>

        <section className="chat-content">
          {messages.length === 0 && (
            <div className="chat-welcome">
              <h2>
                {isSQL
                  ? "Welcome to SQL Q&A"
                  : "Welcome to CounselBot"}
              </h2>

              <p>
                {isSQL
                  ? "Ask natural-language questions about authorized database records. CounselBot will generate and execute secure SQL."
                  : "Ask questions about legal documents, policies, matters, and compliance requirements."}
              </p>

              <div className="suggestion-list">
                {currentSuggestions.map((suggestion, index) => (
                  <button
                    key={index}
                    className="suggestion-button"
                    onClick={() => selectSuggestion(suggestion)}
                  >
                    {suggestion}
                  </button>
                ))}
              </div>
            </div>
          )}

          <div className="messages-container">
            {messages.map((message, index) => (
              <div
                key={index}
                className={`message-bubble ${
                  message.role === "user"
                    ? "user-message"
                    : "assistant-message"
                }`}
              >
                <div className="message-role">
                  {message.role === "user" ? "You" : "CounselBot"}
                </div>

                <div className="message-content">
                  {message.role === "assistant" ? (
                    <ReactMarkdown>
                      {normalizeMarkdown(message.content)}
                    </ReactMarkdown>
                  ) : (
                    message.content
                  )}
                </div>

                {/* SQL information */}
                {isSQL && message.role === "assistant" && message.sql && (
                  <div
                    style={{
                      marginTop: "16px",
                      padding: "14px",
                      background: "#f1f5f9",
                      borderRadius: "8px",
                      border: "1px solid #dbe3ed",
                    }}
                  >
                    <div
                      style={{
                        fontWeight: 600,
                        marginBottom: "8px",
                        color: "#334155",
                      }}
                    >
                      Generated SQL
                    </div>

                    <pre
                      style={{
                        whiteSpace: "pre-wrap",
                        overflowX: "auto",
                        fontSize: "13px",
                        padding: "12px",
                        background: "#0f172a",
                        color: "#e2e8f0",
                        borderRadius: "6px",
                        margin: 0,
                      }}
                    >
                      {message.sql}
                    </pre>

                    {message.record_count !== undefined && (
                      <div
                        style={{
                          marginTop: "10px",
                          fontSize: "13px",
                          color: "#475569",
                        }}
                      >
                        Records returned: <strong>{message.record_count}</strong>
                      </div>
                    )}
                  </div>
                )}

                {/* Document sources */}
                {!isSQL &&
                  message.sources &&
                  message.sources.length > 0 && (
                    <div className="sources-section">
                      <h4>Sources</h4>
                      <ul>
                        {message.sources.map((source, sourceIndex) => (
                          <li key={sourceIndex}>
                            {source.source_document ||
                              source.title ||
                              source.doc_id ||
                              `Source ${sourceIndex + 1}`}
                          </li>
                        ))}
                      </ul>
                    </div>
                  )}
              </div>
            ))}

            {chatLoading && (
              <div className="message-bubble assistant-message">
                <div className="message-role">CounselBot</div>
                <p>
                  {isSQL
                    ? "Generating and executing secure SQL..."
                    : "Searching legal documents and generating answer..."}
                </p>
              </div>
            )}
          </div>

          {chatError && <div className="chat-error">{chatError}</div>}
        </section>

        <form
          className="chat-input-area"
          onSubmit={(e) => {
            e.preventDefault();
            handleSendQuestion();
          }}
        >
          <textarea
            value={question}
            onChange={(e) => setQuestion(e.target.value)}
            placeholder={
              isSQL
                ? "Ask a question about contracts or litigation..."
                : "Ask CounselBot a question..."
            }
            rows={2}
            disabled={chatLoading}
            onKeyDown={(e) => {
              if (e.key === "Enter" && !e.shiftKey) {
                e.preventDefault();
                handleSendQuestion();
              }
            }}
          />

          <button type="submit" disabled={!question.trim() || chatLoading}>
            {chatLoading ? "Searching..." : "Send"}
          </button>
        </form>
      </main>
    );
  }

  /* ---------------- DASHBOARD ---------------- */

  if (currentUser) {
    return (
      <main className="dashboard-page">
        <header className="dashboard-header">
          <div>
            <h1>CounselBot</h1>
            <p>Veridian Legal Hub</p>
          </div>

          <div className="dashboard-user">
            <div>
              <strong>{currentUser.username}</strong>
              <span>{currentUser.role.replaceAll("_", " ")}</span>
            </div>

            <button onClick={handleLogout}>Logout</button>
          </div>
        </header>

        <section className="dashboard-content">
          <div className="dashboard-welcome">
            <h2>Welcome, {currentUser.username}</h2>
            <p>Select a tool to get started.</p>
          </div>

          <div className="dashboard-cards">
            <div className="dashboard-card">
              <h3>Document Q&A</h3>
              <p>
                Ask questions about legal documents, policies, contracts, and
                matters. Answers are based on documents you are authorized to
                access.
              </p>

              <button
                onClick={() => {
                  setActiveMode("documents");
                  setMessages([]);
                  setQuestion("");
                  setChatError("");
                }}
              >
                Open Document Q&A
              </button>
            </div>

            <div className="dashboard-card">
              <h3>SQL Q&A</h3>
              <p>
                Query authorized contract and litigation information using
                natural language. SQL is generated securely and displayed for
                transparency.
              </p>

              <button
                onClick={() => {
                  setActiveMode("sql");
                  setMessages([]);
                  setQuestion("");
                  setChatError("");
                }}
              >
                Open SQL Q&A
              </button>
            </div>
          </div>

          <div className="security-notice">
            <h3>🔒 Security & Ethical Walls</h3>
            <p>
              CounselBot enforces role-based access controls and matter
              restrictions. You can only retrieve information that your account
              is authorized to access.
            </p>
          </div>
        </section>
      </main>
    );
  }

  /* ---------------- LOGIN SCREEN ---------------- */

  return (
    <main className="login-page">
      <div className="login-card">
        <div className="login-brand">
          <h1>CounselBot</h1>
          <p>Veridian Legal Hub</p>
        </div>

        <h2>Sign in</h2>
        <p className="login-subtitle">Secure legal document intelligence</p>

        <form onSubmit={handleLogin}>
          <label htmlFor="username">Username</label>
          <input
            id="username"
            type="text"
            value={username}
            onChange={(e) => setUsername(e.target.value)}
            placeholder="Enter your username"
            required
          />

          <label htmlFor="password">Password</label>
          <input
            id="password"
            type="password"
            value={password}
            onChange={(e) => setPassword(e.target.value)}
            placeholder="Enter your password"
            required
          />

          {loginError && <div className="login-error">{loginError}</div>}

          <button type="submit" disabled={loginLoading}>
            {loginLoading ? "Signing in..." : "Sign in"}
          </button>
        </form>
      </div>
    </main>
  );
}
