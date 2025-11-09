# main.py
from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from typing import List, Optional, Dict, Any
import pandas as pd
import numpy as np
import re
import logging
from datetime import datetime

# Configure logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

app = FastAPI(
    title="RedString Smart Matcher API",
    description="AI-powered candidate matching engine with weighted scoring",
    version="2.0.0"
)

# CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

class Weights(BaseModel):
    experience: float
    technology: float
    skills: float
    location: float
    education: float

class JobDescription(BaseModel):
    text: str
    weights: Weights

class CandidateMatch(BaseModel):
    id: int
    name: str
    score: float
    role: str
    experience: str
    location: str
    match_reasons: List[str]
    status: str
    last_active: str
    skills: List[str]
    technologies: List[str]
    education: str
    score_breakdown: Dict[str, float]
    remote_ok: bool
    notice_period: int
    current_ctc: float
    expected_ctc: float
    projects_count: int
    github_stars: int
    certifications: str
    spoken_languages: str
    current_company_size: str
    degree_major: str
    institute_tier: str
    availability_date: str

class MatchResponse(BaseModel):
    matches: List[CandidateMatch]
    total_candidates: int
    search_criteria: Dict[str, Any]
    weights_used: Dict[str, float]

# Enhanced Data Loader that handles all CSV columns
def load_profiles():
    """Load candidate profiles from CSV with all columns"""
    try:
        file_paths = [
            "candidates.csv",
            "./candidates.csv", 
            "backend/candidates.csv",
            "./backend/candidates.csv",
            "data/candidates.csv",
            "candidate_data.csv"
        ]
        
        df = None
        loaded_path = None
        
        for file_path in file_paths:
            try:
                df = pd.read_csv(file_path)
                loaded_path = file_path
                logger.info(f"✅ Loaded data from {file_path}")
                logger.info(f"📊 Columns found: {list(df.columns)}")
                logger.info(f"📊 Shape: {df.shape}")
                break
            except FileNotFoundError:
                continue
            except Exception as e:
                logger.warning(f"Failed to load {file_path}: {e}")
                continue
        
        if df is None:
            logger.warning("❌ No CSV file found. Creating enhanced mock data...")
            return create_enhanced_mock_data()
        
        # Comprehensive data cleaning and validation for all columns
        df = clean_and_validate_data(df)
        logger.info(f"📊 Successfully loaded {len(df)} candidates from {loaded_path}")
        
        # Log sample data to verify all columns
        if len(df) > 0:
            sample = df.iloc[0]
            logger.info("📊 Sample candidate data:")
            for col in df.columns:
                logger.info(f"   {col}: {sample.get(col, 'N/A')}")
        
        return df
        
    except Exception as e:
        logger.error(f"❌ Critical error loading data: {e}")
        return create_enhanced_mock_data()

def clean_and_validate_data(df):
    """Clean and validate all columns from the CSV"""
    df_clean = df.copy()
    
    # Define default values for all expected columns
    default_values = {
        'id': 0,
        'full_name': 'Unknown Candidate',
        'current_role': 'Not Specified',
        'years_experience': 0,
        'primary_technology': 'Not Specified',
        'all_skills': '',
        'location_city': 'Not Specified',
        'location_region': 'Not Specified',
        'remote_open': False,
        'notice_period_days': 30,
        'last_active_days': 90,
        'education_level': 'Not Specified',
        'degree_major': 'Not Specified',
        'institute_tier': 'Not Specified',
        'current_company_size': 'Not Specified',
        'current_ctc_lpa': 0,
        'expected_ctc_lpa': 0,
        'projects_count': 0,
        'github_stars': 0,
        'certifications': '',
        'spoken_languages': 'English',
        'availability_date': 'Not Specified'
    }
    
    # Fill missing values with appropriate defaults
    for column, default_value in default_values.items():
        if column in df_clean.columns:
            df_clean[column] = df_clean[column].fillna(default_value)
        else:
            logger.warning(f"⚠️ Column '{column}' not found in CSV, adding with default values")
            df_clean[column] = default_value
    
    # Ensure numeric fields are numeric
    numeric_fields = [
        'years_experience', 'last_active_days', 'notice_period_days',
        'current_ctc_lpa', 'expected_ctc_lpa', 'projects_count', 'github_stars'
    ]
    
    for field in numeric_fields:
        if field in df_clean.columns:
            df_clean[field] = pd.to_numeric(df_clean[field], errors='coerce').fillna(0)
    
    # Clean string fields
    string_fields = [
        'full_name', 'current_role', 'primary_technology', 'location_city',
        'location_region', 'education_level', 'degree_major', 'institute_tier',
        'current_company_size', 'certifications', 'spoken_languages', 'availability_date'
    ]
    
    for field in string_fields:
        if field in df_clean.columns:
            df_clean[field] = df_clean[field].astype(str).str.strip()
    
    # Ensure boolean fields are boolean
    if 'remote_open' in df_clean.columns:
        df_clean['remote_open'] = df_clean['remote_open'].astype(bool)
    
    logger.info(f"✅ Data cleaning completed. Final columns: {list(df_clean.columns)}")
    return df_clean

def create_enhanced_mock_data():
    """Create comprehensive mock data matching the CSV structure"""
    mock_data = {
        'id': list(range(1, 16)),
        'full_name': [
            'Raj Sharma', 'Priya Patel', 'Amit Kumar', 'Sneha Reddy', 'Vikram Singh',
            'Anjali Mehta', 'Rohan Desai', 'Kavya Iyer', 'Arun Joshi', 'Neha Gupta',
            'Sanjay Verma', 'Pooja Mishra', 'Rahul Nair', 'Divya Choudhary', 'Manish Tiwari'
        ],
        'current_role': [
            'Senior Python Developer', 'Full Stack Developer', 'DevOps Engineer', 
            'Data Scientist', 'Backend Developer', 'Frontend Developer', 'ML Engineer',
            'Software Engineer', 'Tech Lead', 'Product Manager', 'System Architect',
            'Mobile Developer', 'Database Administrator', 'Cloud Engineer', 'QA Engineer'
        ],
        'years_experience': [5, 4, 6, 3, 7, 2, 4, 3, 8, 6, 10, 1, 5, 4, 3],
        'primary_technology': [
            'Python', 'JavaScript', 'Docker', 'Python', 'Java', 'React', 'Python',
            'Java', 'Python', 'Product', 'System Design', 'Flutter', 'SQL', 'AWS', 'Testing'
        ],
        'all_skills': [
            'Python,Django,SQL,AWS,Machine Learning',
            'JavaScript,React,Node.js,HTML,CSS',
            'Docker,Kubernetes,AWS,CI/CD,Linux',
            'Python,Machine Learning,SQL,Pandas,TensorFlow',
            'Java,Spring,SQL,Microservices,Hibernate',
            'React,JavaScript,HTML,CSS,Redux',
            'Python,Machine Learning,Deep Learning,NLP,Computer Vision',
            'Java,Spring Boot,SQL,REST API,Maven',
            'Python,Leadership,Architecture,SQL,AWS',
            'Product Management,Agile,SQL,Analytics,Communication',
            'System Design,Architecture,Cloud,Microservices,Security',
            'Flutter,Dart,Mobile Development,Firebase,API',
            'SQL,Database Design,Performance Tuning,Backup,Security',
            'AWS,Cloud,DevOps,Python,Infrastructure',
            'Testing,Automation,Selenium,Java,QA'
        ],
        'location_city': [
            'Bengaluru', 'Remote', 'Hyderabad', 'Bengaluru', 'Pune',
            'Delhi', 'Mumbai', 'Chennai', 'Bengaluru', 'Gurgaon',
            'Remote', 'Pune', 'Hyderabad', 'Bengaluru', 'Noida'
        ],
        'location_region': [
            'South', 'Remote', 'South', 'South', 'West',
            'North', 'West', 'South', 'South', 'North',
            'Remote', 'West', 'South', 'South', 'North'
        ],
        'remote_open': [True, True, False, True, False, True, True, False, True, True, True, False, True, False, True],
        'notice_period_days': [15, 30, 60, 30, 45, 15, 30, 60, 30, 90, 30, 15, 45, 60, 30],
        'last_active_days': [2, 7, 15, 3, 30, 1, 5, 45, 10, 60, 90, 2, 25, 7, 14],
        'education_level': [
            'B.Tech Computer Science', 'M.Tech IT', 'B.Tech ECE', 'M.Sc Data Science', 
            'B.E Computer Science', 'B.Sc Computer Science', 'M.Tech Computer Science',
            'B.Tech IT', 'MBA Tech', 'MBA', 'M.Tech Computer Science', 'B.Tech CSE',
            'B.Tech Computer Science', 'M.Sc Computer Science', 'B.Tech IT'
        ],
        'degree_major': [
            'Computer Science', 'Information Technology', 'Electronics', 'Data Science',
            'Computer Science', 'Computer Science', 'Computer Science', 'IT',
            'Business Technology', 'Business Administration', 'Computer Science',
            'Computer Science', 'Computer Science', 'Computer Science', 'IT'
        ],
        'institute_tier': [
            'Tier 1', 'Tier 2', 'Tier 1', 'Tier 1', 'Tier 2',
            'Tier 3', 'Tier 1', 'Tier 2', 'Tier 1', 'Tier 1',
            'Tier 1', 'Tier 2', 'Tier 1', 'Tier 1', 'Tier 2'
        ],
        'current_company_size': [
            'Large', 'Medium', 'Large', 'Startup', 'Large',
            'Medium', 'Large', 'Medium', 'Large', 'Large',
            'Large', 'Startup', 'Large', 'Medium', 'Medium'
        ],
        'current_ctc_lpa': [18.5, 12.0, 16.0, 14.5, 20.0, 8.0, 15.0, 10.0, 25.0, 18.0, 30.0, 6.0, 16.0, 12.0, 9.0],
        'expected_ctc_lpa': [22.0, 15.0, 20.0, 18.0, 25.0, 12.0, 20.0, 15.0, 30.0, 25.0, 35.0, 10.0, 20.0, 18.0, 14.0],
        'projects_count': [12, 8, 15, 6, 20, 4, 8, 5, 25, 10, 30, 3, 12, 7, 6],
        'github_stars': [45, 12, 28, 35, 60, 5, 42, 8, 85, 3, 120, 2, 25, 15, 7],
        'certifications': [
            'AWS Certified', 'React Certified', 'Kubernetes Certified', 'Data Science Certified',
            'Java Certified', 'Frontend Certified', 'ML Certified', 'Java Spring Certified',
            'Architecture Certified', 'PMP Certified', 'Cloud Architect Certified',
            'Mobile Dev Certified', 'Database Certified', 'AWS Certified', 'QA Certified'
        ],
        'spoken_languages': [
            'English,Hindi', 'English,Hindi,Gujarati', 'English,Hindi', 'English,Hindi,Telugu',
            'English,Hindi', 'English,Hindi', 'English,Hindi,Tamil', 'English,Hindi',
            'English,Hindi', 'English,Hindi', 'English,Hindi', 'English,Hindi',
            'English,Hindi,Malayalam', 'English,Hindi', 'English,Hindi'
        ],
        'availability_date': [
            'Immediate', '30 days', '60 days', 'Immediate', '45 days',
            'Immediate', '30 days', '60 days', '30 days', '90 days',
            '30 days', 'Immediate', '45 days', '60 days', '30 days'
        ]
    }
    return pd.DataFrame(mock_data)

# Enhanced Scoring Engine that uses all available data
class AdvancedScoringEngine:
    def __init__(self):
        self.weights = {
            "experience": 25,
            "technology": 25,
            "skills": 25,
            "location": 15,
            "education": 10
        }
        self.search_criteria = {
            "target_technologies": ["Python", "JavaScript", "Java"],
            "required_skills": ["Python", "SQL", "Docker"],
            "preferred_locations": ["Bengaluru", "Hyderabad", "Remote"],
            "required_experience": 3,
            "strict_matching": False
        }
    
    def update_weights(self, new_weights):
        """Update weights with validation"""
        total = sum(new_weights.values())
        if total != 100:
            logger.warning(f"Weights sum to {total}, normalizing to 100")
            for key in new_weights:
                new_weights[key] = (new_weights[key] / total) * 100
        self.weights = new_weights
    
    def update_search_criteria(self, new_criteria):
        self.search_criteria.update(new_criteria)
    
    def _safe_get(self, profile, field, default=None):
        """Safely get value from profile with comprehensive error handling"""
        try:
            value = profile.get(field, default)
            if pd.isna(value) or value is None or value == "":
                return default
            return value
        except Exception as e:
            logger.debug(f"Error getting field {field}: {e}")
            return default
    
    def _calculate_experience_score(self, profile):
        """Enhanced experience scoring using years_experience"""
        try:
            required_exp = self.search_criteria.get("required_experience", 0)
            candidate_exp = self._safe_get(profile, 'years_experience', 0)
            
            if candidate_exp == 0 or candidate_exp is None:
                return 20
            
            if candidate_exp < required_exp:
                exp_gap = required_exp - candidate_exp
                penalty = min(exp_gap * 15, 70)
                return max(30, 100 - penalty)
            elif candidate_exp == required_exp:
                return 85
            else:
                extra_exp = candidate_exp - required_exp
                bonus = min(extra_exp * 5, 25)
                return min(110, 85 + bonus)
                
        except Exception as e:
            logger.error(f"Experience score error: {e}")
            return 10
    
    def _calculate_location_score(self, profile):
        """Enhanced location matching using location_city and remote_open"""
        try:
            location = self._safe_get(profile, 'location_city', '')
            remote_ok = self._safe_get(profile, 'remote_open', False)
            location_region = self._safe_get(profile, 'location_region', '')
            
            if not location or location == 'Not Specified':
                return 25
            
            preferred_locations = self.search_criteria.get("preferred_locations", [])
            location_lower = location.lower()
            
            # Exact match bonus
            for pref_loc in preferred_locations:
                if pref_loc.lower() == location_lower:
                    return 100
            
            # Partial match
            for pref_loc in preferred_locations:
                if pref_loc.lower() in location_lower or location_lower in pref_loc.lower():
                    return 80
            
            # Remote work consideration
            if remote_ok and "Remote" in preferred_locations:
                return 70
            
            # Region-based matching
            if location_region and any(region in location_region.lower() for region in ['south', 'north', 'east', 'west']):
                return 40
            
            return 20
            
        except Exception as e:
            logger.error(f"Location score error: {e}")
            return 15
    
    def _calculate_tech_score(self, profile):
        """Enhanced technology matching using primary_technology and all_skills"""
        try:
            tech = self._safe_get(profile, 'primary_technology', '')
            all_skills = self._safe_get(profile, 'all_skills', '')
            certifications = self._safe_get(profile, 'certifications', '')
            
            target_techs = self.search_criteria.get("target_technologies", [])
            
            if not tech and not all_skills:
                return 10
            
            # Check primary technology
            tech_score = 0
            if tech and tech != 'Not Specified':
                tech_lower = tech.lower()
                for target in target_techs:
                    if target.lower() in tech_lower or tech_lower in target.lower():
                        tech_score = 90
                        break
            
            # Check all skills for additional matches
            skills_score = 0
            if all_skills:
                skills_list = [s.strip().lower() for s in all_skills.split(',')]
                target_lower = [t.lower() for t in target_techs]
                
                matches = len(set(skills_list) & set(target_lower))
                if matches > 0:
                    skills_score = min(80, 40 + (matches * 20))
            
            # Certifications bonus
            cert_bonus = 0
            if certifications:
                cert_lower = certifications.lower()
                for target in target_techs:
                    if target.lower() in cert_lower:
                        cert_bonus += 10
            
            return max(tech_score, skills_score, 20) + min(cert_bonus, 10)
            
        except Exception as e:
            logger.error(f"Tech score error: {e}")
            return 15
    
    def _calculate_skills_score(self, profile):
        """Enhanced skills matching using all_skills"""
        try:
            skills_str = self._safe_get(profile, 'all_skills', '')
            projects_count = self._safe_get(profile, 'projects_count', 0)
            github_stars = self._safe_get(profile, 'github_stars', 0)
            
            if not skills_str:
                return 15
            
            required_skills = self.search_criteria.get("required_skills", [])
            if not required_skills:
                return 50
            
            profile_skills = [s.strip().lower() for s in skills_str.split(',')]
            required_lower = [s.lower() for s in required_skills]
            
            matches = len(set(profile_skills) & set(required_lower))
            match_percentage = (matches / len(required_skills)) * 100
            
            # Bonus for projects and GitHub activity
            project_bonus = min(projects_count * 2, 15)
            github_bonus = min(github_stars * 0.5, 10)
            
            return min(100, match_percentage + project_bonus + github_bonus)
            
        except Exception as e:
            logger.error(f"Skills score error: {e}")
            return 10
    
    def _calculate_education_score(self, profile):
        """Enhanced education scoring using education_level, degree_major, and institute_tier"""
        try:
            education = self._safe_get(profile, 'education_level', '')
            degree_major = self._safe_get(profile, 'degree_major', '')
            institute_tier = self._safe_get(profile, 'institute_tier', '')
            
            if not education or education == 'Not Specified':
                return 30
            
            education_rank = {
                'phd': 95, 'doctorate': 95,
                'masters': 85, 'm.tech': 85, 'm.sc': 80, 'mba': 80,
                'bachelors': 70, 'b.tech': 75, 'b.e': 75, 'b.sc': 65,
                'diploma': 55, 'associate': 50,
                'high school': 30
            }
            
            education_lower = education.lower()
            base_score = 50
            
            for level, score in education_rank.items():
                if level in education_lower:
                    base_score = score
                    break
            
            # Institute tier bonus
            tier_bonus = 0
            if 'tier 1' in institute_tier.lower():
                tier_bonus = 15
            elif 'tier 2' in institute_tier.lower():
                tier_bonus = 10
            elif 'tier 3' in institute_tier.lower():
                tier_bonus = 5
            
            # Degree major relevance
            major_bonus = 0
            cs_keywords = ['computer', 'software', 'information technology', 'it', 'cs', 'data science']
            if any(keyword in degree_major.lower() for keyword in cs_keywords):
                major_bonus = 10
            
            return min(100, base_score + tier_bonus + major_bonus)
            
        except Exception as e:
            logger.error(f"Education score error: {e}")
            return 25
    
    def calculate_composite_score(self, profile):
        """Calculate final composite score with comprehensive breakdown"""
        try:
            raw_scores = {
                "experience": self._calculate_experience_score(profile),
                "technology": self._calculate_tech_score(profile),
                "skills": self._calculate_skills_score(profile),
                "location": self._calculate_location_score(profile),
                "education": self._calculate_education_score(profile)
            }
            
            weighted_score = 0
            for category, score in raw_scores.items():
                weight = self.weights.get(category, 0)
                weighted_score += score * (weight / 100)
            
            final_score = max(0, min(100, weighted_score))
            
            return round(final_score, 2), raw_scores
            
        except Exception as e:
            logger.error(f"Composite score error for profile {profile.get('full_name', 'Unknown')}: {e}")
            return 0, {}

# Enhanced Search Runner
class AdvancedSearchRunner:
    def __init__(self, df):
        self.df = df
        self.scoring_engine = AdvancedScoringEngine()
    
    def search_profiles(self, min_score_threshold=20):
        """Search and score all profiles with filtering"""
        try:
            scored_profiles = []
            
            for idx, profile in self.df.iterrows():
                score, breakdown = self.scoring_engine.calculate_composite_score(profile)
                
                if score >= min_score_threshold:
                    scored_profile = {
                        'composite_score': score,
                        'score_breakdown': breakdown,
                        **profile.to_dict()
                    }
                    scored_profiles.append(scored_profile)
            
            scored_profiles.sort(key=lambda x: x['composite_score'], reverse=True)
            
            logger.info(f"🔍 Found {len(scored_profiles)} candidates above threshold {min_score_threshold}")
            return scored_profiles
            
        except Exception as e:
            logger.error(f"Search error: {e}")
            return []

# Initialize data and engine
try:
    df = load_profiles()
    search_runner = AdvancedSearchRunner(df)
    logger.info(f"✅ Advanced backend initialized with {len(df)} candidates")
    logger.info(f"✅ Available columns: {list(df.columns)}")
except Exception as e:
    logger.error(f"❌ Backend initialization failed: {e}")
    df = create_enhanced_mock_data()
    search_runner = AdvancedSearchRunner(df)

# Enhanced Utility Functions
def extract_requirements_from_jd(jd_text: str) -> Dict[str, Any]:
    """Enhanced requirements extraction from job description"""
    try:
        experience = 3
        exp_patterns = [
            r'(\d+)\+?\s*years?[\s\w]*experience',
            r'experience[\s\w]*of\s*(\d+)\+?\s*years?',
            r'(\d+)\+?\s*years?[\s\w]*in[\s\w]*role',
            r'minimum\s*(\d+)\+?\s*years?',
            r'at least\s*(\d+)\+?\s*years?'
        ]
        
        for pattern in exp_patterns:
            exp_match = re.search(pattern, jd_text.lower())
            if exp_match:
                experience = int(exp_match.group(1))
                break
        
        tech_keywords = ["python", "javascript", "java", "react", "node", "django", "flask", "sql", "mongodb"]
        skill_keywords = ["docker", "aws", "machine learning", "devops", "ci/cd", "rest api", "microservices", "agile"]
        location_keywords = ["bengaluru", "bangalore", "hyderabad", "remote", "pune", "chennai", "delhi", "mumbai"]
        
        extracted_techs = []
        extracted_skills = []
        extracted_locations = []
        
        jd_lower = jd_text.lower()
        
        for tech in tech_keywords:
            if tech in jd_lower:
                extracted_techs.append(tech.title())
        
        for skill in skill_keywords:
            if skill in jd_lower:
                extracted_skills.append(skill.title())
        
        for location in location_keywords:
            if location in jd_lower:
                extracted_locations.append(location.title())
        
        if not extracted_techs:
            extracted_techs = ["Python", "JavaScript", "Java"]
        if not extracted_skills:
            extracted_skills = ["Python", "SQL", "Docker"]
        if not extracted_locations:
            extracted_locations = ["Bengaluru", "Hyderabad", "Remote"]
        
        return {
            "technologies": extracted_techs,
            "skills": extracted_skills,
            "locations": extracted_locations,
            "experience": experience,
            "required_experience": experience,
            "raw_text": jd_text,
            "extraction_confidence": "high" if len(extracted_techs) > 1 else "medium"
        }
        
    except Exception as e:
        logger.error(f"JD extraction error: {e}")
        return get_default_requirements()

def get_default_requirements():
    return {
        "technologies": ["Python", "JavaScript", "Java"],
        "skills": ["Python", "SQL", "Docker"],
        "locations": ["Bengaluru", "Hyderabad", "Remote"],
        "experience": 3,
        "required_experience": 3,
        "raw_text": "",
        "extraction_confidence": "low"
    }

def convert_weights_format(frontend_weights: Weights) -> Dict[str, float]:
    return {
        "experience": frontend_weights.experience,
        "technology": frontend_weights.technology,
        "skills": frontend_weights.skills,
        "location": frontend_weights.location,
        "education": frontend_weights.education
    }

def format_match_reasons(breakdown: Dict[str, float], profile) -> List[str]:
    reasons = []
    candidate_exp = profile.get('years_experience', 0)
    
    if breakdown.get("experience", 0) >= 80:
        reasons.append(f"Strong experience ({candidate_exp} years)")
    elif breakdown.get("experience", 0) >= 60:
        reasons.append(f"Good experience fit ({candidate_exp} years)")
    
    if breakdown.get("location", 0) >= 80:
        reasons.append("Perfect location match")
    elif breakdown.get("location", 0) >= 60:
        reasons.append("Good location alignment")
    
    if breakdown.get("technology", 0) >= 80:
        reasons.append("Excellent tech stack match")
    elif breakdown.get("technology", 0) >= 60:
        reasons.append("Good technology alignment")
    
    if breakdown.get("skills", 0) >= 80:
        reasons.append("Strong skills match")
    elif breakdown.get("skills", 0) >= 60:
        reasons.append("Good skills overlap")
    
    if breakdown.get("education", 0) >= 80:
        reasons.append("Strong educational background")
    
    return reasons if reasons else ["Good overall fit based on multiple factors"]

def get_candidate_status(last_active_days):
    if last_active_days <= 7:
        return "Active", "Recently"
    elif last_active_days <= 30:
        return "Available", "This month"
    elif last_active_days <= 60:
        return "Less Active", "Over month ago"
    else:
        return "Inactive", "Over 2 months ago"

# Enhanced API Routes
@app.get("/")
async def root():
    return {
        "message": "RedString Smart Matcher API", 
        "status": "active",
        "version": "2.0.0",
        "candidates_loaded": len(df) if df is not None else 0,
        "columns_available": list(df.columns) if df is not None else []
    }

@app.get("/health")
async def health_check():
    if df is None:
        raise HTTPException(status_code=500, detail="Backend not initialized")
    
    return {
        "status": "healthy", 
        "candidates_loaded": len(df),
        "backend": "advanced",
        "algorithm": "weighted_scoring_v2",
        "data_columns": list(df.columns)
    }

@app.post("/api/match-candidates")
async def match_candidates(job_data: JobDescription):
    try:
        if search_runner is None:
            raise HTTPException(status_code=500, detail="Search runner not initialized")
        
        logger.info(f"🔍 Starting advanced search for JD with {len(job_data.text)} chars")
        
        extracted_data = extract_requirements_from_jd(job_data.text)
        required_exp = extracted_data["experience"]
        
        logger.info(f"🎯 Extracted requirements: {required_exp} years, {len(extracted_data['technologies'])} technologies")
        
        backend_weights = convert_weights_format(job_data.weights)
        search_runner.scoring_engine.update_weights(backend_weights)
        search_runner.scoring_engine.update_search_criteria({
            "target_technologies": extracted_data["technologies"],
            "required_skills": extracted_data["skills"],
            "preferred_locations": extracted_data["locations"],
            "required_experience": required_exp
        })
        
        raw_results = search_runner.search_profiles(min_score_threshold=10)
        
        matches = []
        for i, result in enumerate(raw_results[:15]):
            candidate_exp = result.get('years_experience', 0)
            last_active_days = result.get('last_active_days', 30)
            status, last_active_text = get_candidate_status(last_active_days)
            
            skills_str = result.get('all_skills', '')
            skills_list = [s.strip() for s in skills_str.split(',')] if skills_str else []
            
            matches.append({
                "id": result.get('id', i + 1),
                "name": result.get('full_name', 'Unknown'),
                "score": result.get('composite_score', 0),
                "role": result.get('current_role', 'Developer'),
                "experience": f"{candidate_exp} years",
                "location": result.get('location_city', 'Unknown'),
                "match_reasons": format_match_reasons(result.get('score_breakdown', {}), result),
                "status": status,
                "last_active": last_active_text,
                "skills": skills_list,
                "technologies": [result.get('primary_technology', 'Unknown')],
                "education": result.get('education_level', 'Not specified'),
                "score_breakdown": result.get('score_breakdown', {}),
                "remote_ok": result.get('remote_open', False),
                "notice_period": result.get('notice_period_days', 0),
                "current_ctc": result.get('current_ctc_lpa', 0),
                "expected_ctc": result.get('expected_ctc_lpa', 0),
                "projects_count": result.get('projects_count', 0),
                "github_stars": result.get('github_stars', 0),
                "certifications": result.get('certifications', ''),
                "spoken_languages": result.get('spoken_languages', 'English'),
                "current_company_size": result.get('current_company_size', 'Not Specified'),
                "degree_major": result.get('degree_major', 'Not Specified'),
                "institute_tier": result.get('institute_tier', 'Not Specified'),
                "availability_date": result.get('availability_date', 'Not Specified')
            })
        
        logger.info(f"✅ Found {len(matches)} high-quality matches")
        return {
            "matches": matches,
            "total_candidates": len(df),
            "search_criteria": extracted_data,
            "weights_used": backend_weights,
            "algorithm_version": "advanced_v2"
        }
        
    except Exception as e:
        logger.error(f"❌ Search error: {str(e)}")
        raise HTTPException(status_code=500, detail=str(e))

@app.get("/api/candidates/count")
async def get_candidate_count():
    return {
        "count": len(df) if df is not None else 0,
        "data_source": "enhanced_dataset"
    }

@app.get("/api/debug/candidates-sample")
async def debug_candidates_sample():
    if df is None:
        return {"error": "Data not loaded"}
    
    sample = df.head(5).to_dict('records')
    
    return {
        "sample_candidates": sample,
        "total_candidates": len(df),
        "columns_available": list(df.columns)
    }

@app.get("/api/algorithm/info")
async def get_algorithm_info():
    return {
        "algorithm": "Weighted Composite Scoring v2.0",
        "description": "Advanced matching algorithm using all available candidate data",
        "data_columns_used": [
            "years_experience", "primary_technology", "all_skills", "location_city", 
            "remote_open", "education_level", "degree_major", "institute_tier",
            "projects_count", "github_stars", "certifications"
        ],
        "weight_categories": {
            "experience": "Based on years_experience vs required experience",
            "technology": "Based on primary_technology and all_skills matching",
            "skills": "Based on all_skills, projects_count, and github_stars",
            "location": "Based on location_city, location_region, and remote_open",
            "education": "Based on education_level, degree_major, and institute_tier"
        }
    }

if __name__ == "__main__":
    import uvicorn
    uvicorn.run("main:app", host="0.0.0.0", port=8000, reload=True)