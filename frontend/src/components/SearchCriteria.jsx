import React from "react";

const SearchCriteria = ({ criteria, onSearch, isSearching }) => {
  if (!criteria) {
    return (
      <div className="card">
        <h3 className="section-title">🔍 Extracted Requirements</h3>
        <p className="info-text">
          No requirements extracted yet. Paste a job description and click
          "Extract Requirements".
        </p>
        <div
          style={{
            background: "rgba(59, 130, 246, 0.05)",
            border: "1px solid rgba(59, 130, 246, 0.2)",
            padding: "1rem",
            borderRadius: "8px",
            marginTop: "1rem",
          }}
        >
          <p style={{ fontSize: "0.875rem", color: "#64748b", margin: 0 }}>
            💡 <strong>Tip:</strong> Use the sample JD to see how it works, or
            paste your own job description to extract requirements
            automatically.
          </p>
        </div>
      </div>
    );
  }

  const { technologies, skills, locations, experience } = criteria;

  return (
    <div className="card">
      <h3 className="section-title">🔍 Extracted Requirements</h3>

      <div className="criteria-section">
        <h4 className="criteria-subtitle">🎯 Experience Level</h4>
        <div className="experience-badge">{experience}+ years experience</div>
      </div>

      <div className="criteria-section">
        <h4 className="criteria-subtitle">💻 Technologies</h4>
        <div className="tags-container">
          {technologies.length > 0 ? (
            technologies.map((tech, index) => (
              <span key={index} className="tag tech-tag">
                {tech}
              </span>
            ))
          ) : (
            <span className="text-light">No technologies detected</span>
          )}
        </div>
      </div>

      <div className="criteria-section">
        <h4 className="criteria-subtitle">🛠️ Skills & Competencies</h4>
        <div className="tags-container">
          {skills.length > 0 ? (
            skills.map((skill, index) => (
              <span key={index} className="tag skill-tag">
                {skill}
              </span>
            ))
          ) : (
            <span className="text-light">No skills detected</span>
          )}
        </div>
      </div>

      <div className="criteria-section">
        <h4 className="criteria-subtitle">📍 Locations</h4>
        <div className="tags-container">
          {locations.length > 0 ? (
            locations.map((location, index) => (
              <span key={index} className="tag location-tag">
                {location}
              </span>
            ))
          ) : (
            <span className="text-light">No locations detected</span>
          )}
        </div>
      </div>

      <div className="criteria-section">
        <button
          className="btn-primary search-btn"
          onClick={onSearch}
          disabled={isSearching}
        >
          {isSearching ? (
            <>
              <span className="loading-spinner"></span>
              Finding Best Matches...
            </>
          ) : (
            "🚀 Find Top Candidates"
          )}
        </button>

        <p
          style={{
            fontSize: "0.75rem",
            color: "#64748b",
            textAlign: "center",
            marginTop: "8px",
          }}
        >
          Matching against 200+ active profiles
        </p>
      </div>
    </div>
  );
};

export default SearchCriteria;
