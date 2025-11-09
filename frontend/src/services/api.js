const API_BASE_URL = "http://localhost:8000"; // Your Uvicorn server

export const apiService = {
  // Health check
  async healthCheck() {
    try {
      const response = await fetch(`${API_BASE_URL}/`);
      return await response.json();
    } catch (error) {
      throw new Error(`Backend connection failed: ${error.message}`);
    }
  },

  // Match candidates
  async matchCandidates(jobDescription, weights) {
    const response = await fetch(`${API_BASE_URL}/api/match-candidates`, {
      method: "POST",
      headers: {
        "Content-Type": "application/json",
      },
      body: JSON.stringify({
        text: jobDescription,
        weights: weights,
      }),
    });

    if (!response.ok) {
      throw new Error(`API error: ${response.status}`);
    }

    return await response.json();
  },

  // Get candidate count
  async getCandidateCount() {
    const response = await fetch(`${API_BASE_URL}/api/candidates/count`);
    return await response.json();
  },
};
