import React from "react";

const ProfileModal = ({ candidate, isOpen, onClose }) => {
  if (!isOpen || !candidate) return null;

  // Enhanced candidate data with fallbacks
  const candidateData = {
    // Basic info
    name: candidate.name || "Unknown Candidate",
    role: candidate.role || "Not specified",
    score: candidate.score || 0,
    location: candidate.location || "Not specified",
    experience: candidate.experience || "Not specified",
    education: candidate.education || "Not specified",

    // Skills & tech
    skills: candidate.skills || [],
    technologies: candidate.technologies || [],

    // Status & availability
    status: candidate.status || "Unknown",
    last_active: candidate.last_active || "Recently",
    remote_ok: candidate.remote_ok || false,
    notice_period: candidate.notice_period || 0,

    // Compensation (from backend if available)
    current_ctc: candidate.current_ctc || 0,
    expected_ctc: candidate.expected_ctc || 0,

    // Additional details
    projects_count: candidate.projects_count || 0,
    github_stars: candidate.github_stars || 0,
    current_company_size: candidate.current_company_size || "Not specified",
    spoken_languages: candidate.spoken_languages || "Not specified",
    certifications: candidate.certifications || "",

    // Match reasons
    match_reasons: candidate.match_reasons || ["Good overall match"],
  };

  const getStatusColor = (status) => {
    switch (status) {
      case "Active":
        return "#10b981";
      case "Available":
        return "#3b82f6";
      case "Less Active":
        return "#f59e0b";
      default:
        return "#6b7280";
    }
  };

  const getNoticePeriodText = (days) => {
    if (!days || days === 0) return "Immediate";
    if (days <= 15) return "Immediate";
    if (days <= 30) return "30 days";
    if (days <= 60) return "60 days";
    return "90 days";
  };

  const formatSalary = (lpa) => {
    if (!lpa || lpa === 0) return "Not disclosed";
    return `₹${lpa} LPA`;
  };

  return (
    <div className="modal-overlay" onClick={onClose}>
      <div className="modal-content" onClick={(e) => e.stopPropagation()}>
        {/* Header */}
        <div className="modal-header">
          <div className="candidate-basic-info">
            <div className="name-score-row">
              <h2>{candidateData.name}</h2>
              <div className="score-badge-large">
                {candidateData.score}% Match
              </div>
            </div>
            <p className="candidate-role">{candidateData.role}</p>
            <div className="candidate-meta-compact">
              <span>📍 {candidateData.location}</span>
              <span>💼 {candidateData.experience}</span>
              <span>🎓 {candidateData.education}</span>
            </div>
          </div>
          <button className="close-btn" onClick={onClose}>
            ✕
          </button>
        </div>

        <div className="modal-body">
          {/* Left Column - Core Information */}
          <div className="modal-left">
            {/* Professional Summary */}
            <div className="info-section">
              <h3>Professional Summary</h3>
              <div className="info-grid-compact">
                <div className="info-item">
                  <label>Current Role</label>
                  <span>{candidateData.role}</span>
                </div>
                <div className="info-item">
                  <label>Experience</label>
                  <span>{candidateData.experience}</span>
                </div>
                <div className="info-item">
                  <label>Primary Tech</label>
                  <span>
                    {candidateData.technologies[0] || "Not specified"}
                  </span>
                </div>
                <div className="info-item">
                  <label>Education</label>
                  <span>{candidateData.education}</span>
                </div>
              </div>
            </div>

            {/* Skills & Technologies */}
            <div className="info-section">
              <h3>Technical Skills</h3>
              <div className="skills-grid-compact">
                {candidateData.skills.slice(0, 8).map((skill, index) => (
                  <span key={index} className="skill-tag-small">
                    {skill.trim()}
                  </span>
                ))}
                {candidateData.skills.length > 8 && (
                  <span className="skill-tag-small more-skills">
                    +{candidateData.skills.length - 8} more
                  </span>
                )}
              </div>
            </div>

            {/* Primary Technologies */}
            <div className="info-section">
              <h3>Primary Technologies</h3>
              <div className="tech-grid">
                {candidateData.technologies.map((tech, index) => (
                  <span key={index} className="tech-tag">
                    {tech}
                  </span>
                ))}
              </div>
            </div>
          </div>

          {/* Right Column - Detailed Info */}
          <div className="modal-right">
            {/* Availability & Status */}
            <div className="info-section">
              <h3>Availability</h3>
              <div className="availability-grid-compact">
                <div className="availability-item">
                  <label>Status</label>
                  <span
                    className="status-badge"
                    style={{ background: getStatusColor(candidateData.status) }}
                  >
                    {candidateData.status}
                  </span>
                </div>
                <div className="availability-item">
                  <label>Last Active</label>
                  <span>{candidateData.last_active}</span>
                </div>
                <div className="availability-item">
                  <label>Remote Work</label>
                  <span
                    className={
                      candidateData.remote_ok ? "remote-ok" : "remote-no"
                    }
                  >
                    {candidateData.remote_ok
                      ? "✅ Remote OK"
                      : "❌ Prefers Office"}
                  </span>
                </div>
                <div className="availability-item">
                  <label>Notice Period</label>
                  <span className="notice-period">
                    {getNoticePeriodText(candidateData.notice_period)}
                  </span>
                </div>
              </div>
            </div>

            {/* Compensation */}
            <div className="info-section">
              <h3>Compensation</h3>
              <div className="compensation-grid-compact">
                <div className="comp-item">
                  <label>Current CTC</label>
                  <span className="salary current">
                    {formatSalary(candidateData.current_ctc)}
                  </span>
                </div>
                <div className="comp-item">
                  <label>Expected CTC</label>
                  <span className="salary expected">
                    {formatSalary(candidateData.expected_ctc)}
                  </span>
                </div>
              </div>
            </div>

            {/* Additional Details */}
            <div className="info-section">
              <h3>Additional Details</h3>
              <div className="details-grid-compact">
                <div className="detail-item">
                  <label>Projects</label>
                  <span>{candidateData.projects_count || "N/A"}</span>
                </div>
                <div className="detail-item">
                  <label>GitHub</label>
                  <span>{candidateData.github_stars || "N/A"} stars</span>
                </div>
                <div className="detail-item">
                  <label>Company Size</label>
                  <span>{candidateData.current_company_size}</span>
                </div>
                <div className="detail-item">
                  <label>Languages</label>
                  <span>{candidateData.spoken_languages}</span>
                </div>
              </div>
            </div>

            {/* Match Reasons */}
            <div className="info-section">
              <h3>Match Reasons</h3>
              <div className="match-reasons-compact">
                {candidateData.match_reasons.map((reason, index) => (
                  <div key={index} className="match-reason-item">
                    <span className="reason-bullet">•</span>
                    <span className="reason-text">{reason}</span>
                  </div>
                ))}
              </div>
            </div>
          </div>
        </div>

        {/* Action Buttons */}
        <div className="modal-actions-compact">
          <button className="btn-contact">📞 Contact</button>
          <button className="btn-interview">📋 Interview</button>
          <button className="btn-shortlist">⭐ Shortlist</button>
          <button className="btn-download">📥 Download CV</button>
        </div>
      </div>
    </div>
  );
};

export default ProfileModal;
