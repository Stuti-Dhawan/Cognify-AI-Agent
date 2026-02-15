import pandas as pd
import numpy as np
from pathlib import Path

class DecisionEngine:
    """
    Core decision engine implementing Multi-Criteria Decision Making (MCDM)
    Combines weighted scoring with TOPSIS for job ranking
    """
    
    def __init__(self):
        """Initialize and load knowledge base"""
        self.dataset_path = Path(__file__).parent / 'dataset'
        self.load_knowledge_base()
    
    def load_knowledge_base(self):
        """Load all knowledge base CSV files"""
        try:
            self.jobs_df = pd.read_csv(self.dataset_path / 'jobs.csv')
            self.market_trends_df = pd.read_csv(self.dataset_path / 'market_trends.csv')
            self.salary_benchmarks_df = pd.read_csv(self.dataset_path / 'salary_benchmarks.csv')
            self.skill_requirements_df = pd.read_csv(self.dataset_path / 'skill_requirements.csv')
            print(f"✓ Loaded {len(self.jobs_df)} jobs from knowledge base")
        except Exception as e:
            print(f"Error loading knowledge base: {e}")
            # Create empty dataframes as fallback
            self.jobs_df = pd.DataFrame()
            self.market_trends_df = pd.DataFrame()
            self.salary_benchmarks_df = pd.DataFrame()
            self.skill_requirements_df = pd.DataFrame()
    
    def calculate_skill_match(self, user_skills, job_skills):
        """
        Calculate skill compatibility score
        Uses Jaccard similarity coefficient
        """
        if not user_skills or not job_skills:
            return 0.5  # Default neutral score
        
        user_set = set([s.lower().strip() for s in user_skills])
        job_set = set([s.lower().strip() for s in job_skills.split(',')])
        
        intersection = len(user_set.intersection(job_set))
        union = len(user_set.union(job_set))
        
        if union == 0:
            return 0.5
        
        return intersection / union
    
    def normalize_salary(self, salary, min_sal, max_sal):
        """Normalize salary to 0-1 scale"""
        if max_sal == min_sal:
            return 0.5
        return (salary - min_sal) / (max_sal - min_sal)
    
    def calculate_weighted_score(self, job, weights, user_profile):
        """
        Calculate final weighted score for a job
        Uses weighted sum of normalized criteria
        """
        # Salary score (normalized)
        min_sal = self.jobs_df['Salary_INR'].min()
        max_sal = self.jobs_df['Salary_INR'].max()
        salary_score = self.normalize_salary(job['Salary_INR'], min_sal, max_sal)
        
        # Growth score (already 0-1)
        growth_score = job['Growth_Rate']
        
        # Stability score (already 0-1)
        stability_score = job['Stability_Score']
        
        # Work-life balance score (already 0-1)
        wlb_score = job['Work_Life_Balance']
        
        # Skill match score
        skill_score = self.calculate_skill_match(
            user_profile.get('skills', []),
            job['Key_Skills']
        )
        
        # Calculate weighted sum
        final_score = (
            weights['salary'] * salary_score +
            weights['growth'] * growth_score +
            weights['stability'] * stability_score +
            weights['work_life_balance'] * wlb_score +
            weights['skill_match'] * skill_score
        )
        
        return final_score, salary_score, skill_score
    
    def apply_topsis(self, df, weights):
        """
        Apply TOPSIS (Technique for Order Preference by Similarity to Ideal Solution)
        More sophisticated than simple weighted scoring
        """
        # Criteria columns
        criteria = ['Salary_Score', 'Growth_Rate', 'Stability_Score', 
                   'Work_Life_Balance', 'Skill_Match_Score']
        
        # Create decision matrix
        decision_matrix = df[criteria].values
        
        # Normalize decision matrix
        norms = np.sqrt((decision_matrix ** 2).sum(axis=0))
        normalized = decision_matrix / norms
        
        # Apply weights
        weight_array = np.array([
            weights['salary'],
            weights['growth'],
            weights['stability'],
            weights['work_life_balance'],
            weights['skill_match']
        ])
        weighted = normalized * weight_array
        
        # Ideal and negative-ideal solutions
        ideal = weighted.max(axis=0)
        negative_ideal = weighted.min(axis=0)
        
        # Calculate distances
        dist_ideal = np.sqrt(((weighted - ideal) ** 2).sum(axis=1))
        dist_negative = np.sqrt(((weighted - negative_ideal) ** 2).sum(axis=1))
        
        # Calculate TOPSIS score
        topsis_score = dist_negative / (dist_ideal + dist_negative)
        
        return topsis_score
    
    def analyze_jobs(self, user_profile, preferences):
        """
        Main analysis function
        Returns ranked job recommendations
        """
        # Make a copy of jobs dataframe
        results = self.jobs_df.copy()
        
        # Filter by experience if specified
        experience = user_profile.get('experience', 0)
        # Allow ±2 years flexibility
        results = results[
            (results['Experience_Required'] >= max(0, experience - 2)) &
            (results['Experience_Required'] <= experience + 3)
        ]
        
        # Filter by location preference if not "No Preference"
        location_pref = user_profile.get('location_preference', 'No Preference')
        if location_pref != 'No Preference':
            results = results[
                (results['Location'] == location_pref) | 
                (results['Remote_Option'] == 'Yes')
            ]
        
        # Calculate scores for each job
        scores = []
        salary_scores = []
        skill_scores = []
        
        for idx, job in results.iterrows():
            score, sal_score, skl_score = self.calculate_weighted_score(
                job, preferences, user_profile
            )
            scores.append(score)
            salary_scores.append(sal_score)
            skill_scores.append(skl_score)
        
        results['Final_Score'] = scores
        results['Salary_Score'] = salary_scores
        results['Skill_Match_Score'] = skill_scores
        
        # Apply TOPSIS for more sophisticated ranking
        if len(results) > 5:
            topsis_scores = self.apply_topsis(results, preferences)
            # Combine weighted score and TOPSIS (70-30 weight)
            results['Final_Score'] = 0.7 * results['Final_Score'] + 0.3 * topsis_scores
        
        # Sort by final score
        results = results.sort_values('Final_Score', ascending=False)
        
        # Add market insights
        results = self.enrich_with_market_data(results)
        
        return results.reset_index(drop=True)
    
    def enrich_with_market_data(self, df):
        """Add market trend and salary benchmark data"""
        # Merge with market trends
        df = df.merge(
            self.market_trends_df[['Role', 'Five_Year_Growth_Percent', 'Future_Outlook']],
            left_on='Job_Title',
            right_on='Role',
            how='left'
        )
        
        # Merge with salary benchmarks
        df = df.merge(
            self.salary_benchmarks_df[['Role', 'Average_INR']],
            left_on='Job_Title',
            right_on='Role',
            how='left'
        )
        
        return df
    
    def generate_explanation(self, job, preferences, user_profile):
        """
        Generate human-readable explanation for why this job ranks high
        """
        explanation = []
        
        # Salary analysis
        if job['Salary_Score'] > 0.75:
            explanation.append(f"<strong>💰 Competitive Compensation:</strong> The offered salary of ₹{job['Salary_INR']/100000:.1f}L is in the top tier for this role.")
        elif job['Salary_Score'] > 0.5:
            explanation.append(f"<strong>💰 Fair Compensation:</strong> The salary of ₹{job['Salary_INR']/100000:.1f}L aligns with market standards.")
        else:
            explanation.append(f"<strong>💰 Entry-level Compensation:</strong> The salary of ₹{job['Salary_INR']/100000:.1f}L reflects early-career positioning, but offers growth potential.")
        
        # Growth analysis
        if job['Growth_Rate'] > 0.75:
            explanation.append(f"<strong>📈 Excellent Growth Trajectory:</strong> This role shows {job['Growth_Rate']*100:.0f}% growth potential, indicating strong market demand and career advancement opportunities.")
        elif job['Growth_Rate'] > 0.5:
            explanation.append(f"<strong>📈 Solid Growth Potential:</strong> With {job['Growth_Rate']*100:.0f}% growth indicators, this role offers steady career progression.")
        
        # Stability analysis
        if job['Stability_Score'] > 0.8:
            explanation.append(f"<strong>🛡️ High Job Security:</strong> This position offers exceptional stability ({job['Stability_Score']*100:.0f}% score), ideal for long-term planning.")
        
        # Work-life balance
        if job['Work_Life_Balance'] > 0.75:
            explanation.append(f"<strong>⚖️ Healthy Work-Life Balance:</strong> This role prioritizes employee wellbeing with a {job['Work_Life_Balance']*100:.0f}% balance rating.")
        elif job['Work_Life_Balance'] < 0.6:
            explanation.append(f"<strong>⚖️ High Performance Culture:</strong> This fast-paced environment may be demanding but offers accelerated learning.")
        
        # Skill match
        if job['Skill_Match_Score'] > 0.7:
            explanation.append(f"<strong>🎯 Excellent Skill Alignment:</strong> Your skills strongly match this role's requirements, enabling you to contribute from day one.")
        elif job['Skill_Match_Score'] > 0.4:
            explanation.append(f"<strong>🎯 Growth Opportunity:</strong> While there's some skill overlap, this role offers chances to develop new competencies.")
        
        # Location analysis
        if job.get('Remote_Option') == 'Yes':
            explanation.append(f"<strong>🌍 Flexible Work:</strong> Remote work option provides location independence.")
        
        # Priority alignment
        top_priority = max(preferences, key=preferences.get)
        priority_names = {
            'salary': 'compensation',
            'growth': 'career growth',
            'stability': 'job security',
            'work_life_balance': 'work-life balance',
            'skill_match': 'skill utilization'
        }
        explanation.append(f"<br><strong>🎯 Alignment with Your Priorities:</strong> This recommendation strongly aligns with your emphasis on {priority_names[top_priority]}.")
        
        return "<br><br>".join(explanation)
    
    def get_industry_insights(self, role):
        """Get industry trends for a specific role"""
        trend = self.market_trends_df[self.market_trends_df['Role'] == role]
        if not trend.empty:
            return trend.iloc[0].to_dict()
        return None