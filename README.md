# Smart Profile Matching Engine

## 🚀 Overview

A full-stack application that revolutionizes talent matching using a dynamic, weighted scoring system. This Smart Profile Matching Engine goes beyond traditional binary filters by allowing users to assign relative importance to different criteria, ensuring highly relevant and prioritized profile matching.

## 🎯 Problem Statement

Traditional talent matching tools treat all criteria as equally important, failing to capture the nuanced priorities of recruiters. This engine solves that by implementing a customizable weighted scoring algorithm that calculates Composite Relevance Scores based on the relative importance of each parameter.

## ✨ Features

### Core Functionality
- **Dynamic Weighted Scoring Engine** - Proprietary algorithm calculating Composite Relevance Scores (0-100)
- **Customizable Parameter Weights** - Users can assign variable importance to different criteria
- **Intelligent Edge Case Handling** - Gracefully manages missing data in profiles
- **Smart Ranking System** - Profiles sorted by relevance score in descending order

### User Interface
- **Interactive Weight Controls** - Sliders/input fields for parameter importance
- **Real-time Results** - Instant ranking based on current weight configuration
- **Score Breakdown** - Detailed sub-scores for each weighted parameter
- **Clean Visualization** - Intuitive display of profile matches and scoring details

## 🛠️ Tech Stack

### Frontend
- **React** with Vite
- Modern CSS with responsive design
- Component-based architecture

### Backend
- **Python** with custom scoring engine
- Robust data processing and algorithm implementation
- RESTful API architecture

## 📁 Project Structure

```
resistemack/
├── backend/
│   ├── __pycache__/
│   ├── data_loader.py
│   ├── main.py
│   ├── scoring_engine.py
│   ├── search_runner.py
│   └── requirements.txt
├── frontend/
│   ├── src/
│   │   ├── components/
│   │   ├── services/
│   │   ├── assets/
│   │   ├── App.jsx
│   │   └── main.jsx
│   ├── public/
│   └── package.json
├── csv_ds.csv (Sample dataset)
└── README.md
```

## 🚀 Quick Start

### Prerequisites
- Node.js (v14 or higher)
- Python (v3.8 or higher)
- npm or yarn

### Installation & Running

1. **Clone the repository**
```bash
git clone https://github.com/YOUR_USERNAME/resistemack.git
cd resistemack
```

2. **Backend Setup**
```bash
cd backend
pip install -r requirements.txt
python main.py
```
Server runs on `http://localhost:5000`

3. **Frontend Setup**
```bash
cd frontend
npm install
npm run dev
```
App runs on `http://localhost:5173`

## 💡 How It Works

### 1. Parameter Weighting
Users assign importance weights to key parameters:
- Location
- Experience Level
- Technology Stack
- Education Years
- Specific Skills

### 2. Scoring Algorithm
The engine calculates:
- **Composite Relevance Score**: Overall match quality (0-100)
- **Parameter Sub-scores**: Individual scores for each criterion
- **Weighted Aggregation**: Custom formula incorporating user preferences

### 3. Smart Ranking
- Profiles sorted by Composite Relevance Score
- Edge cases handled intelligently
- Missing data doesn't break the scoring system

## 📊 Sample Dataset

The application includes 50-100 sample profiles with variations in:
- Geographic locations
- Experience levels (0-15+ years)
- Technology specializations
- Educational backgrounds
- Skill combinations

## 🎥 Demonstration

### Demo Flow (5-minute presentation):
1. **Setup**: Configure parameter weights using interactive controls
2. **Execution**: Run the search with customized importance criteria
3. **Analysis**: Review ranked results with score breakdowns
4. **Comparison**: Show impact of weight adjustments on result quality

### Impact Analysis Example:
**Scenario**: Changing "Location" weight from 10% to 40% dramatically improves top candidate relevance for location-sensitive roles, demonstrating superior matching compared to binary location filters.

## 🔧 API Endpoints

- `POST /api/calculate-scores` - Calculate relevance scores with custom weights
- `GET /api/profiles` - Retrieve all profiles with scoring
- `GET /api/parameters` - Get available weighting parameters

## 🌟 Key Advantages

- **Superior to Binary Filtering**: Captures nuanced preferences
- **Customizable Relevance**: Adapts to specific hiring needs
- **Intelligent Handling**: Manages incomplete profile data
- **Transparent Scoring**: Clear breakdown of match reasons
- **Time-Efficient**: Reduces manual candidate screening

## 📈 Future Enhancements

- Machine learning-based weight suggestions
- Advanced parameter correlations
- Bulk profile processing
- Integration with popular HR platforms
- Advanced filtering options

## 👥 Contributors

Built during the hackathon by [Your Team Name]

## 📄 License

MIT License - feel free to use this project for learning and development purposes.

---

**Built with ❤️ for the RedString Hackathon**