import { useState, useEffect } from "react";
import Dashboard from "./pages/Dashboard";
import ImportMeeting from "./pages/ImportMeeting";
import ErrorBoundary from "./components/ErrorBoundary";
import "./App.css";

function getInitialTheme() {
  const stored = localStorage.getItem("theme");
  if (stored === "dark" || stored === "light") return stored;
  return window.matchMedia("(prefers-color-scheme: dark)").matches ? "dark" : "light";
}

export default function App() {
  const [page, setPage] = useState("dashboard");
  const [theme, setTheme] = useState(getInitialTheme);

  useEffect(() => {
    document.documentElement.setAttribute("data-theme", theme);
  }, [theme]);

  function toggleTheme() {
    setTheme((t) => {
      const next = t === "dark" ? "light" : "dark";
      localStorage.setItem("theme", next);
      return next;
    });
  }

  return (
    <div className="app">
      <header className="app-header">
        <h1 onClick={() => setPage("dashboard")} style={{ cursor: "pointer" }}>
          Minutes to Action
        </h1>
        <nav>
          <button
            className={page === "dashboard" ? "active" : ""}
            onClick={() => setPage("dashboard")}
          >
            Dashboard
          </button>
          <button
            className={page === "import" ? "active" : ""}
            onClick={() => setPage("import")}
          >
            Import Notes
          </button>
          <button onClick={toggleTheme} aria-label="Toggle colour theme">
            {theme === "dark" ? "☀ Light" : "☾ Dark"}
          </button>
        </nav>
      </header>

      <main className="app-main">
        {page === "dashboard" && (
          <Dashboard onNewMeeting={() => setPage("import")} />
        )}
        {page === "import" && (
          <ErrorBoundary key={page}>
            <ImportMeeting onDone={() => setPage("dashboard")} />
          </ErrorBoundary>
        )}
      </main>
    </div>
  );
}
