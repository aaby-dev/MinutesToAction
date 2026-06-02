import { useState } from "react";
import Dashboard from "./pages/Dashboard";
import ImportMeeting from "./pages/ImportMeeting";
import ErrorBoundary from "./components/ErrorBoundary";
import "./App.css";

export default function App() {
  const [page, setPage] = useState("dashboard");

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
