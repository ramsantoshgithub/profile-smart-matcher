import React, { useState, useEffect } from "react";
import Header from "./components/Header";
import WeightControls from "./components/WeightControls";
import SearchCriteria from "./components/SearchCriteria";
import ResultsList from "./components/ResultsList";
import JobDescriptionUpload from "./components/JobDescriptionUpload";
import { apiService } from "./services/api";

function App() {
  const [weights, setWeights] = useState({
    experience: 30,
    technology: 25,
    skills: 20,
    location: 15,
    education: 10,
  });

  const [searchCriteria, setSearchCriteria] = useState(null);
  const [searchResults, setSearchResults] = useState([]);
  const [isSearching, setIsSearching] = useState(false);
  const [backendStatus, setBackendStatus] = useState("checking");
  const [candidateCount, setCandidateCount] = useState(200); // Default fallback

  // Check backend connection on app load
  useEffect(() => {
    checkBackendConnection();
  }, []);

  const checkBackendConnection = async () => {
    try {
      const health = await apiService.healthCheck();
      setBackendStatus("connected");

      // Get actual candidate count from backend
      const countData = await apiService.getCandidateCount();
      setCandidateCount(countData.count || 200);
    } catch (error) {
      console.error("Backend connection failed:", error);
      setBackendStatus("disconnected");
    }
  };

  const handleJobDescriptionExtract = (extractedData) => {
    setSearchCriteria(extractedData);
  };

  const handleSearch = async () => {
    if (!searchCriteria) {
      alert("Please extract requirements from a job description first.");
      return;
    }

    if (backendStatus === "disconnected") {
      alert(
        "Backend server is not connected. Please ensure your Python server is running."
      );
      return;
    }

    setIsSearching(true);
    setSearchResults([]);

    try {
      const response = await apiService.matchCandidates(
        searchCriteria.rawText || "",
        weights
      );

      setSearchResults(response.matches);
    } catch (error) {
      console.error("Search failed:", error);
      alert("Search failed. Please check your backend connection.");
      // Fallback to mock data
      setSearchResults(getMockResults());
    } finally {
      setIsSearching(false);
    }
  };

  // Fallback mock data if backend fails
  const getMockResults = () => [
    {
      id: 1,
      name: "Raj Sharma",
      score: 92,
      role: "Senior Python Developer",
      experience: "5 years",
      location: "Bengaluru",
      match_reasons: ["Python Expert", "Django Framework", "AWS Certified"],
      status: "Available",
      last_active: "2 days ago",
      skills: ["Python", "Django", "AWS", "SQL"],
      technologies: ["Python", "Django", "PostgreSQL", "Docker"],
      education: "B.Tech Computer Science",
    },
  ];

  return (
    <div className="app">
      <Header candidateCount={candidateCount} backendStatus={backendStatus} />

      <div className="container main-content">
        {backendStatus === "disconnected" && (
          <div
            style={{
              background: "#fef2f2",
              border: "1px solid #fecaca",
              color: "#dc2626",
              padding: "12px 16px",
              borderRadius: "8px",
              marginBottom: "1rem",
              display: "flex",
              alignItems: "center",
              gap: "8px",
            }}
          >
            ⚠️ <strong>Backend Disconnected</strong> - Using mock data. Please
            start your Python server.
          </div>
        )}

        <div className="app-grid">
          <div className="sidebar">
            <JobDescriptionUpload
              onJobDescriptionExtract={handleJobDescriptionExtract}
            />

            <WeightControls weights={weights} onWeightsChange={setWeights} />

            <SearchCriteria
              criteria={searchCriteria}
              onSearch={handleSearch}
              isSearching={isSearching}
            />
          </div>

          <div className="results-area">
            <ResultsList
              results={searchResults}
              loading={isSearching}
              criteria={searchCriteria}
            />
          </div>
        </div>
      </div>
    </div>
  );
}

export default App;
