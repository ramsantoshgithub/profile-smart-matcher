import React, { useState } from "react";

const Header = ({ candidateCount, backendStatus }) => {
  const [darkMode, setDarkMode] = useState(false);

  const toggleTheme = () => {
    setDarkMode(!darkMode);
    document.documentElement.setAttribute(
      "data-theme",
      darkMode ? "light" : "dark"
    );
  };

  return (
    <header className="gradient-header">
      <div className="container">
        <div className="header-content">
          <div className="logo-section">
            <div className="logo">🎯</div>
            <div>
              <h1 className="app-title">RedString Smart Matcher</h1>
              <p className="app-subtitle">
                Intelligent Candidate Matching Engine
              </p>
            </div>
          </div>
          <div className="header-actions">
            <div className="profile-count">
              <span>📊 {candidateCount} Profiles</span>
              {backendStatus === "connected" && (
                <span
                  style={{
                    fontSize: "0.7em",
                    background: "#10b981",
                    padding: "2px 6px",
                    borderRadius: "8px",
                  }}
                >
                  ● Live
                </span>
              )}
            </div>
            <button className="theme-toggle" onClick={toggleTheme}>
              {darkMode ? "☀️ Light" : "🌙 Dark"}
            </button>
          </div>
        </div>
      </div>
    </header>
  );
};

export default Header;
