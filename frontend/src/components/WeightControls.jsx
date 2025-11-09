import React from "react";

const WeightControls = ({ weights, onWeightsChange }) => {
  const handleWeightChange = (key, value) => {
    const newValue = Math.max(0, Math.min(50, parseInt(value) || 0));
    onWeightsChange((prev) => ({
      ...prev,
      [key]: newValue,
    }));
  };

  const totalWeight = Object.values(weights).reduce(
    (sum, weight) => sum + weight,
    0
  );

  const applyPreset = (preset) => {
    switch (preset) {
      case "balanced":
        onWeightsChange({
          experience: 30,
          technology: 25,
          skills: 20,
          location: 15,
          education: 10,
        });
        break;
      case "tech":
        onWeightsChange({
          experience: 20,
          technology: 40,
          skills: 25,
          location: 10,
          education: 5,
        });
        break;
      case "culture":
        onWeightsChange({
          experience: 25,
          technology: 20,
          skills: 30,
          location: 15,
          education: 10,
        });
        break;
      default:
        break;
    }
  };

  const weightCategories = [
    {
      key: "experience",
      label: "Work Experience",
      description: "Years of relevant experience",
      icon: "💼",
    },
    {
      key: "technology",
      label: "Technology Stack",
      description: "Programming languages & frameworks",
      icon: "💻",
    },
    {
      key: "skills",
      label: "Core Skills",
      description: "Technical & soft skills",
      icon: "🛠️",
    },
    {
      key: "location",
      label: "Location",
      description: "Geographic preference",
      icon: "📍",
    },
    {
      key: "education",
      label: "Education",
      description: "Academic qualifications",
      icon: "🎓",
    },
  ];

  return (
    <div className="card matching-weights-card">
      <div className="section-header">
        <h3 className="section-title">⚖️ Matching Weights</h3>
        <div className={`total-weight ${totalWeight > 100 ? "error" : ""}`}>
          {totalWeight}% Total
        </div>
      </div>

      {totalWeight > 100 && (
        <div
          style={{
            background: "rgba(239, 68, 68, 0.1)",
            border: "1px solid rgba(239, 68, 68, 0.3)",
            color: "#dc2626",
            padding: "8px 12px",
            borderRadius: "6px",
            fontSize: "0.875rem",
            marginBottom: "1rem",
            display: "flex",
            alignItems: "center",
            gap: "8px",
          }}
        >
          ⚠️ Total weight exceeds 100%. Please adjust weights.
        </div>
      )}

      <div className="preset-buttons">
        <button className="preset-btn" onClick={() => applyPreset("balanced")}>
          ⚖️ Balanced Focus
        </button>
        <button className="preset-btn" onClick={() => applyPreset("tech")}>
          💻 Tech Heavy
        </button>
        <button className="preset-btn" onClick={() => applyPreset("culture")}>
          🤝 Skills Focus
        </button>
      </div>

      <div style={{ marginBottom: "1.5rem" }}>
        <p
          style={{
            fontSize: "0.875rem",
            color: "var(--text-light)",
            textAlign: "center",
            margin: 0,
          }}
        >
          Adjust sliders to prioritize what matters most for this role
        </p>
      </div>

      <div className="weights-grid">
        {weightCategories.map((category) => (
          <div key={category.key} className="control-group">
            <div className="control-header">
              <div
                style={{ display: "flex", alignItems: "center", gap: "8px" }}
              >
                <span style={{ fontSize: "1.1rem" }}>{category.icon}</span>
                <div>
                  <label
                    style={{
                      fontSize: "0.9rem",
                      fontWeight: "600",
                      color: "var(--text-dark)",
                      display: "block",
                    }}
                  >
                    {category.label}
                  </label>
                  <span
                    style={{
                      fontSize: "0.75rem",
                      color: "var(--text-light)",
                      display: "block",
                    }}
                  >
                    {category.description}
                  </span>
                </div>
              </div>
              <span className="weight-value">{weights[category.key]}%</span>
            </div>

            <input
              type="range"
              min="0"
              max="50"
              value={weights[category.key]}
              onChange={(e) => handleWeightChange(category.key, e.target.value)}
              className="weight-slider"
              style={{
                background: `linear-gradient(to right, var(--primary-blue) 0%, var(--primary-blue) ${
                  weights[category.key] * 2
                }%, var(--border) ${
                  weights[category.key] * 2
                }%, var(--border) 100%)`,
              }}
            />

            <div className="slider-labels">
              <span>Low Priority</span>
              <span>High Priority</span>
            </div>
          </div>
        ))}
      </div>

      <div
        style={{
          marginTop: "1.5rem",
          padding: "12px",
          background: "rgba(59, 130, 246, 0.05)",
          border: "1px solid rgba(59, 130, 246, 0.1)",
          borderRadius: "8px",
        }}
      >
        <div style={{ display: "flex", alignItems: "flex-start", gap: "8px" }}>
          <span style={{ fontSize: "0.875rem" }}>💡</span>
          <div>
            <p
              style={{
                fontSize: "0.8rem",
                color: "var(--text-medium)",
                fontWeight: "500",
                margin: "0 0 2px 0",
              }}
            >
              Weight Distribution Guide
            </p>
            <p
              style={{
                fontSize: "0.75rem",
                color: "var(--text-light)",
                margin: 0,
                lineHeight: "1.4",
              }}
            >
              <strong>Experience (25-35%):</strong> Years in role, industry
              experience
              <br />
              <strong>Technology (20-40%):</strong> Specific tools & languages
              <br />
              <strong>Skills (15-30%):</strong> Both technical and soft skills
              <br />
              <strong>Location (5-20%):</strong> Remote vs onsite preference
              <br />
              <strong>Education (5-15%):</strong> Degrees and certifications
            </p>
          </div>
        </div>
      </div>
    </div>
  );
};

export default WeightControls;
