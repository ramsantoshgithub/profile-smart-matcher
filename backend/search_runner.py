from scoring_engine import ScoringEngine

class SearchRunner:
    def __init__(self, df):
        self.df = df
        self.scoring_engine = ScoringEngine()
    
    def search_profiles(self, target_technology=None, target_location=None):
        """Search and rank all profiles"""
        results = []
        
        for _, profile in self.df.iterrows():
            composite_score, breakdown = self.scoring_engine.calculate_composite_score(profile)
            
            results.append({
                "id": profile['id'],
                "name": profile['full_name'],
                "role": profile['current_role'],
                "composite_score": composite_score,
                "breakdown": breakdown,
                "technology": profile['primary_technology'],
                "location": profile['location_city'],
                "experience": profile['years_experience'],
                "skills": profile['all_skills']
            })
        
        # Sort by composite score (highest first)
        results.sort(key=lambda x: x['composite_score'], reverse=True)
        return results
    
    def update_search_weights(self, new_weights):
        self.scoring_engine.update_weights(new_weights)
    
    def update_search_criteria(self, new_criteria):
        self.scoring_engine.update_search_criteria(new_criteria)