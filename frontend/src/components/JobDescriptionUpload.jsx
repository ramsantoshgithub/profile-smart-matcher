import React, { useState } from "react";

const JobDescriptionUpload = ({ onJobDescriptionExtract }) => {
  const [jdText, setJdText] = useState("");
  const [isAnalyzing, setIsAnalyzing] = useState(false);

  const sampleJD = `We are looking for a Senior Python Developer with 5+ years of experience.
  
Requirements:
- Strong Python programming skills
- Experience with Django/Flask frameworks
- Knowledge of SQL databases and Docker
- AWS cloud experience preferred
- Location: Bengaluru or Remote
- Machine Learning experience is a plus`;

  const handleExtract = async () => {
    if (!jdText.trim()) return;
    
    setIsAnalyzing(true);

    // Simulate AI analysis
    setTimeout(() => {
      const extractedData = {
        technologies: extractTechnologies(jdText),
        skills: extractSkills(jdText),
        locations: extractLocations(jdText),
        experience: extractExperience(jdText),
      };

      onJobDescriptionExtract(extractedData);
      setIsAnalyzing(false);
    }, 1500);
  };

  const extractTechnologies = (text) => {
    const techKeywords = [
      "Python", "JavaScript", "Java", "React", "Node.js", 
      "Django", "Flask", "SQL", "MongoDB", "PostgreSQL",
      "Docker", "Kubernetes", "AWS", "Azure", "GCP"
    ];
    return techKeywords.filter((tech) =>
      text.toLowerCase().includes(tech.toLowerCase())
    );
  };

  const extractSkills = (text) => {
    const skillKeywords = [
      "Python", "SQL", "Docker", "AWS", "React", 
      "Machine Learning", "DevOps", "CI/CD", "REST API",
      "Microservices", "Agile", "Scrum"
    ];
    return skillKeywords.filter((skill) =>
      text.toLowerCase().includes(skill.toLowerCase())
    );
  };

  const extractLocations = (text) => {
    const locationKeywords = [
      "Bengaluru", "Bangalore", "Hyderabad", "Remote", 
      "Pune", "Chennai", "Delhi", "Mumbai", "Gurgaon"
    ];
    return locationKeywords.filter((location) =>
      text.toLowerCase().includes(location.toLowerCase())
    );
  };

  const extractExperience = (text) => {
    const expMatch = text.match(/(\d+)\+? years? experience/i);
    return expMatch ? parseInt(expMatch[1]) : 3;
  };

  const useSampleJD = () => {
    setJdText(sampleJD);
  };

  const clearJD = () => {
    setJdText("");
  };

  return (
    <div className="card jd-upload-card">
      <div className="section-header">
        <h3 className="section-title">📄 Job Description Analyzer</h3>
      </div>
      
      <p className="info-text">
        Paste a job description to automatically extract requirements
      </p>

      <div className="jd-actions">
        <button type="button" className="btn-sample" onClick={useSampleJD}>
          Use Sample JD
        </button>
        <button 
          type="button" 
          className="preset-btn" 
          onClick={clearJD}
          disabled={!jdText.trim()}
        >
          Clear
        </button>
      </div>

      <textarea
        value={jdText}
        onChange={(e) => setJdText(e.target.value)}
        placeholder="Paste the job description here..."
        className="jd-textarea"
        rows="6"
      />

      <button
        type="button"
        className="btn-secondary"
        onClick={handleExtract}
        disabled={!jdText.trim() || isAnalyzing}
      >
        {isAnalyzing ? (
          <>
            <span className="loading-spinner"></span>
            Analyzing...
          </>
        ) : (
          "Extract Requirements"
        )}
      </button>
    </div>
  );
};

export default JobDescriptionUpload;