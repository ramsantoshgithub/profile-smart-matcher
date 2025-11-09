def _safe_get(self, profile, field, default=0):
    """Safely get value from profile, return default if missing/NaN"""
    try:
        value = profile.get(field, default)
        if pd.isna(value) or value is None or value == "":
            return default
        return value
    except:
        return default

def _calculate_experience_score(self, profile):
    """Experience scoring with correct attribute name"""
    try:
        required_exp = self.search_criteria.get("required_experience", 0)
        candidate_exp = self._safe_get(profile, 'years_experience', 0)
        
        print(f"🔍 Experience check - Required: {required_exp}, Candidate: {candidate_exp}")
        
        # If candidate has less than required experience, penalize heavily
        if candidate_exp < required_exp:
            exp_gap = required_exp - candidate_exp
            penalty = min(exp_gap * 25, 90)  # Strong penalty for missing experience
            return max(10, 100 - penalty)
        
        # If candidate meets or exceeds requirement
        elif candidate_exp >= required_exp:
            extra_exp = candidate_exp - required_exp
            bonus = min(extra_exp * 8, 30)  # Good bonus for extra experience
            return min(130, 100 + bonus)
        
        return 100
        
    except Exception as e:
        print(f"❌ Experience score error: {e}")
        return 0

def _calculate_location_score(self, profile):
    """Location matching with correct attributes"""
    location = self._safe_get(profile, 'location_city', '')
    remote_ok = self._safe_get(profile, 'remote_open', False)
    
    print(f"📍 Location check - City: {location}, Remote: {remote_ok}")
    
    if not location:
        return 10
    
    preferred_locations = self.search_criteria["preferred_locations"]
    location_lower = location.lower()
    
    # Check if location matches preferred locations
    for pref_loc in preferred_locations:
        if pref_loc.lower() in location_lower:
            return 100
    
    # If no direct match but remote is ok
    if remote_ok:
        return 75
    
    return 25

def _calculate_tech_score(self, profile):
    """Technology matching with correct attributes"""
    tech = self._safe_get(profile, 'primary_technology', '')
    all_skills = self._safe_get(profile, 'all_skills', '')
    
    print(f"💻 Tech check - Primary: {tech}, All Skills: {all_skills[:50]}...")
    
    if not tech and not all_skills:
        return 10
    
    target_techs = self.search_criteria["target_technologies"]
    
    # Check primary technology
    if tech and any(target.lower() in tech.lower() for target in target_techs):
        return 100
    
    # Check all skills
    if all_skills:
        skills_list = [s.strip().lower() for s in all_skills.split(',')]
        target_lower = [t.lower() for t in target_techs]
        
        matches = len(set(skills_list) & set(target_lower))
        if matches > 0:
            return min(100, 60 + (matches * 20))  # Good score for skill matches
    
    return 30

def _calculate_skills_score(self, profile):
    """Skills matching with correct attribute"""
    skills_str = self._safe_get(profile, 'all_skills', '')
    
    print(f"🛠️ Skills check - Skills: {skills_str[:50]}...")
    
    if not skills_str:
        return 10
    
    required_skills = self.search_criteria["required_skills"]
    profile_skills = [s.strip().lower() for s in skills_str.split(',')]
    required_lower = [s.lower() for s in required_skills]
    
    matches = len(set(profile_skills) & set(required_lower))
    match_percentage = (matches / len(required_skills)) * 100
    
    print(f"🛠️ Skills match - {matches}/{len(required_skills)} = {match_percentage}%")
    
    return match_percentage

def _calculate_education_score(self, profile):
    """Education scoring with correct attributes"""
    education = self._safe_get(profile, 'education_level', '')
    
    print(f"🎓 Education check - Level: {education}")
    
    if not education:
        return 10
    
    # Enhanced education scoring
    education_rank = {
        'phd': 95, 'doctorate': 95,
        'masters': 85, 'm.tech': 85, 'm.sc': 80, 'mba': 80,
        'bachelors': 70, 'b.tech': 75, 'b.e': 75, 'b.sc': 65,
        'diploma': 55, 'associate': 50,
        'high school': 30
    }
    
    education_lower = education.lower()
    for level, score in education_rank.items():
        if level in education_lower:
            return score
    
    return 50

def calculate_composite_score(self, profile):
    """Calculate final composite score with debugging"""
    total_score = 0
    
    try:
        scores = {
            "experience": self._calculate_experience_score(profile),
            "location": self._calculate_location_score(profile),
            "technology": self._calculate_tech_score(profile),
            "skills": self._calculate_skills_score(profile),
            "education": self._calculate_education_score(profile)
        }
        
        print(f"📊 Score breakdown for {profile.get('full_name', 'Unknown')}: {scores}")
        
        # Apply weights
        total_score += scores["experience"] * (self.weights["experience_years"] / 100)
        total_score += scores["location"] * (self.weights["location"] / 100)
        total_score += scores["technology"] * (self.weights["primary_technology"] / 100)
        total_score += scores["skills"] * (self.weights["skills_match"] / 100)
        total_score += scores["education"] * (self.weights["education_level"] / 100)
        
        final_score = round(total_score, 2)
        print(f"🎯 Final score: {final_score}")
        
        return final_score, scores
        
    except Exception as e:
        print(f"❌ Composite score error: {e}")
        return 0, {}