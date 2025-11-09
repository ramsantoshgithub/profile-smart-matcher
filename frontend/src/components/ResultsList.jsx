// ResultsList.jsx
import React, { useState } from "react";
import ProfileModal from "./ProfileModal"; // Add this import

const ResultsList = ({ results, loading, criteria }) => {
  const [selectedCandidate, setSelectedCandidate] = useState(null);
  const [isModalOpen, setIsModalOpen] = useState(false);

  // Safely handle undefined results
  const safeResults = results || [];

  const handleViewProfile = (candidate) => {
    setSelectedCandidate(candidate);
    setIsModalOpen(true);
  };

  const handleCloseModal = () => {
    setIsModalOpen(false);
    setSelectedCandidate(null);
  };

  if (loading) {
    return (
      <div className="card">
        <h3 className="section-title">🎯 Candidate Matches</h3>
        <div
          style={{
            display: "flex",
            flexDirection: "column",
            alignItems: "center",
            justifyContent: "center",
            padding: "3rem 1rem",
            textAlign: "center",
          }}
        >
          <div
            className="loading-spinner"
            style={{
              width: "32px",
              height: "32px",
              borderColor: "#3b82f6 transparent transparent transparent",
              marginBottom: "1rem",
            }}
          ></div>
          <p style={{ color: "#64748b", marginBottom: "0.5rem" }}>
            Analyzing 200+ profiles...
          </p>
          <p style={{ fontSize: "0.875rem", color: "#94a3b8" }}>
            Matching candidates based on your criteria
          </p>
        </div>
      </div>
    );
  }

  if (!criteria) {
    return (
      <div className="card">
        <h3 className="section-title">🎯 Candidate Matches</h3>
        <div
          style={{
            display: "flex",
            flexDirection: "column",
            alignItems: "center",
            justifyContent: "center",
            padding: "3rem 1rem",
            textAlign: "center",
          }}
        >
          <div style={{ fontSize: "3rem", marginBottom: "1rem" }}>🔍</div>
          <h4 style={{ color: "#374151", marginBottom: "0.5rem" }}>
            Ready to Find Candidates
          </h4>
          <p style={{ color: "#64748b", textAlign: "center" }}>
            Extract requirements from a job description and click "Find Top
            Candidates" to see matching profiles.
          </p>
        </div>
      </div>
    );
  }

  if (safeResults.length === 0) {
    return (
      <div className="card">
        <h3 className="section-title">🎯 Candidate Matches</h3>
        <div
          style={{
            display: "flex",
            flexDirection: "column",
            alignItems: "center",
            justifyContent: "center",
            padding: "3rem 1rem",
            textAlign: "center",
          }}
        >
          <div style={{ fontSize: "3rem", marginBottom: "1rem" }}>👥</div>
          <h4 style={{ color: "#374151", marginBottom: "0.5rem" }}>
            No Results Yet
          </h4>
          <p style={{ color: "#64748b", textAlign: "center" }}>
            Click "Find Top Candidates" to search through 200+ profiles based on
            your criteria.
          </p>
        </div>
      </div>
    );
  }

  const getScoreColor = (score) => {
    if (score >= 90) return "#10b981";
    if (score >= 80) return "#f59e0b";
    return "#ef4444";
  };

  const getStatusColor = (status) => {
    switch (status) {
      case "Available":
        return "#10b981";
      case "Recently Placed":
        return "#f59e0b";
      case "Not Available":
        return "#ef4444";
      default:
        return "#6b7280";
    }
  };

  return (
    <>
      <div className="card">
        <div className="section-header">
          <h3 className="section-title">🎯 Candidate Matches</h3>
          <span className="total-weight">{safeResults.length} Results</span>
        </div>

        <div style={{ marginBottom: "1rem" }}>
          <p style={{ color: "#64748b", fontSize: "0.9rem" }}>
            Top candidates matching your job requirements, sorted by relevance
            score.
          </p>
        </div>

        <div style={{ display: "flex", flexDirection: "column", gap: "1rem" }}>
          {safeResults.map((candidate) => (
            <div
              key={candidate.id}
              style={{
                border: "1px solid #e5e7eb",
                borderRadius: "8px",
                padding: "1.25rem",
                background: "var(--card-bg)",
                transition: "all 0.3s ease",
              }}
              className="candidate-card"
            >
              <div
                style={{
                  display: "flex",
                  justifyContent: "space-between",
                  alignItems: "flex-start",
                  marginBottom: "1rem",
                }}
              >
                <div style={{ flex: 1 }}>
                  <div
                    style={{
                      display: "flex",
                      alignItems: "center",
                      gap: "0.75rem",
                      marginBottom: "0.5rem",
                    }}
                  >
                    <h4
                      style={{
                        fontSize: "1.1rem",
                        fontWeight: "600",
                        color: "var(--text-dark)",
                        margin: 0,
                      }}
                    >
                      {candidate.name || "Unknown Candidate"}
                    </h4>
                    <span
                      style={{
                        background: getScoreColor(candidate.score || 0),
                        color: "white",
                        padding: "2px 8px",
                        borderRadius: "12px",
                        fontSize: "0.75rem",
                        fontWeight: "600",
                      }}
                    >
                      {candidate.score || 0}% Match
                    </span>
                  </div>

                  <p
                    style={{
                      color: "var(--text-medium)",
                      margin: "0 0 0.5rem 0",
                      fontSize: "0.9rem",
                    }}
                  >
                    {candidate.role || "Developer"} •{" "}
                    {candidate.experience || "Not specified"} •{" "}
                    {candidate.location || "Unknown"}
                  </p>

                  <div
                    style={{
                      display: "flex",
                      alignItems: "center",
                      gap: "1rem",
                      fontSize: "0.8rem",
                    }}
                  >
                    <span
                      style={{
                        color: getStatusColor(candidate.status),
                        fontWeight: "500",
                      }}
                    >
                      {candidate.status || "Unknown"}
                    </span>
                    <span style={{ color: "var(--text-light)" }}>
                      Active: {candidate.last_active || "Recently"}
                    </span>
                  </div>
                </div>

                <button
                  style={{
                    background: "var(--primary-blue)",
                    color: "white",
                    border: "none",
                    padding: "6px 12px",
                    borderRadius: "6px",
                    fontSize: "0.8rem",
                    fontWeight: "500",
                    cursor: "pointer",
                    transition: "all 0.3s ease",
                  }}
                  onMouseOver={(e) => {
                    e.target.style.background = "var(--accent-blue)";
                    e.target.style.transform = "translateY(-1px)";
                  }}
                  onMouseOut={(e) => {
                    e.target.style.background = "var(--primary-blue)";
                    e.target.style.transform = "translateY(0)";
                  }}
                  onClick={() => handleViewProfile(candidate)}
                >
                  View Profile
                </button>
              </div>

              <div>
                <p
                  style={{
                    fontSize: "0.85rem",
                    fontWeight: "500",
                    color: "var(--text-dark)",
                    margin: "0 0 0.5rem 0",
                  }}
                >
                  🎯 Match Reasons:
                </p>
                <div
                  style={{ display: "flex", flexWrap: "wrap", gap: "0.5rem" }}
                >
                  {(candidate.match_reasons || ["Good overall match"]).map(
                    (reason, index) => (
                      <span
                        key={index}
                        style={{
                          background: "rgba(59, 130, 246, 0.1)",
                          color: "var(--primary-blue)",
                          padding: "4px 8px",
                          borderRadius: "12px",
                          fontSize: "0.75rem",
                          border: "1px solid rgba(59, 130, 246, 0.2)",
                        }}
                      >
                        {reason}
                      </span>
                    )
                  )}
                </div>
              </div>
            </div>
          ))}
        </div>

        <div
          style={{
            marginTop: "1.5rem",
            padding: "1rem",
            background: "rgba(59, 130, 246, 0.05)",
            border: "1px solid rgba(59, 130, 246, 0.1)",
            borderRadius: "8px",
          }}
        >
          <p
            style={{
              fontSize: "0.875rem",
              color: "#64748b",
              margin: 0,
              textAlign: "center",
            }}
          >
            💡 <strong>Pro Tip:</strong> Click "View Profile" to see detailed
            candidate information and contact details.
          </p>
        </div>
      </div>

      {/* Profile Modal */}
      <ProfileModal
        candidate={selectedCandidate}
        isOpen={isModalOpen}
        onClose={handleCloseModal}
      />
    </>
  );
};


export default ResultsList;
