# 🧠 Cognify – AI Career Decision Agent

![Cognify Owl](owl.png)

**Making informed career decisions through intelligent AI analysis**

Cognify is an advanced AI-powered career decision support system that uses Multi-Criteria Decision Making (MCDM) algorithms to provide scientifically-backed, explainable job recommendations.

---

## 🎯 Problem Statement

Career decisions are overwhelming due to:
- ❌ Information overload from countless job listings
- ❌ Cognitive bias affecting judgment
- ❌ Inability to objectively compare multiple opportunities
- ❌ No clear framework for decision-making

**Cognify solves this** with structured, data-driven analysis.

---

## 🔍 Features

### Core Capabilities
- **🎯 Multi-Criteria Decision Making** - Uses TOPSIS and weighted scoring algorithms
- **🧠 Skill Alignment Analysis** - Intelligent matching of your skills to job requirements
- **📊 Interactive Visualizations** - Radar charts and comparative analysis
- **💡 Explainable AI** - Clear reasoning for every recommendation
- **🔮 Confidence Estimation** - Shows decision certainty level
- **🦉 AI Mascot Guide** - Contextual assistance throughout the process

### Advanced Features
- **100+ Real Job Database** - Actual market data across tech, finance, healthcare sectors
- **Market Intelligence** - 5-year growth projections and trend analysis
- **Salary Benchmarks** - Entry to senior level compensation data
- **Work-Life Balance Scoring** - Quality of life considerations
- **What-If Scenarios** - Explore how priority changes affect rankings

---

## 🛠 Tech Stack

- **Frontend:** Streamlit (Interactive web app)
- **Backend:** Python with custom MCDM algorithms
- **Data Processing:** Pandas, NumPy
- **Visualization:** Plotly, Matplotlib
- **Algorithms:** TOPSIS, Weighted Sum Model, Jaccard Similarity

---

## 🏗️ Architecture

```
┌─────────────────────────────────────────┐
│         User Interface (Streamlit)       │
│  Profile → Preferences → Analysis → Results
└─────────────────────────────────────────┘
                    ↓
┌─────────────────────────────────────────┐
│         Decision Engine                  │
│  • TOPSIS Algorithm                      │
│  • Weighted Scoring                      │
│  • Skill Matching                        │
│  • Explanation Generation                │
└─────────────────────────────────────────┘
                    ↓
┌─────────────────────────────────────────┐
│         Knowledge Base                   │
│  • 100+ Jobs                            │
│  • Market Trends                        │
│  • Salary Benchmarks                    │
│  • Skill Requirements                   │
└─────────────────────────────────────────┘
```

---

## 🚀 How to Run

### Prerequisites
- Python 3.9 or higher
- pip package manager

### Installation

1. **Clone the repository**
   ```bash
   git clone https://github.com/Stuti-Dhawan/cognify.git
   cd cognify
   ```

2. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

3. **Run the application**
   ```bash
   streamlit run app.py
   ```

4. **Open in browser**
   - App will open at `http://localhost:8501`

---

## 📊 How Cognify Differs from Existing Platforms

| Feature | LinkedIn | Indeed/Naukri | Cognify |
|---------|----------|---------------|---------|
| **Decision Framework** | Keyword matching | Simple filtering | MCDM (TOPSIS + AHP) |
| **Explainability** | None | None | Full reasoning |
| **Long-term Analysis** | Limited | None | 5-year projections |
| **User Control** | Black-box | Passive | Adjustable weights |
| **Knowledge Base** | Company data | Job listings | Market trends + salary data |

**Key Advantages:**
- ✅ Scientific foundation (MCDM algorithms)
- ✅ Complete transparency in scoring
- ✅ Future-oriented recommendations
- ✅ Ethical AI with bias audits

---

## 💡 How It Works

### Step 1: Build Your Profile
Enter your education, experience, skills, and location preferences.

### Step 2: Set Your Priorities
Adjust importance weights for:
- Salary & Compensation
- Career Growth
- Job Stability
- Work-Life Balance
- Skill Match

### Step 3: Analysis
The system:
1. Filters jobs based on your profile
2. Calculates skill compatibility scores
3. Normalizes all criteria to 0-1 scale
4. Applies TOPSIS algorithm
5. Generates final rankings

### Step 4: Results
Review:
- Top 10 ranked opportunities
- Detailed explanations
- Radar chart comparisons
- Pros/cons analysis
- What-if scenarios

---

## 🧮 Algorithms Used

### 1. TOPSIS (Primary Ranking)
```python
# Technique for Order Preference by Similarity to Ideal Solution
score = d- / (d+ + d-)
```
Finds jobs closest to "ideal" solution across all criteria.

### 2. Weighted Sum Model
```python
final_score = Σ(weight_i × normalized_criterion_i)
```
Simple, transparent weighted average with user-defined priorities.

### 3. Jaccard Similarity (Skill Matching)
```python
similarity = |user_skills ∩ job_skills| / |user_skills ∪ job_skills|
```
Measures skill overlap between user and job requirements.

---

## 📁 Project Structure

```
cognify/
├── app.py                      # Main Streamlit application
├── decision_engine.py          # Core MCDM algorithms
├── requirements.txt            # Python dependencies
├── README.md                   # This file
├── SETUP.md                    # Installation guide
├── owl.png                     # AI mascot image
├── Cognify_Project_Explanation.docx  # Project documentation
└── dataset/                    # Knowledge base
    ├── jobs.csv               # 100+ job listings
    ├── market_trends.csv      # Industry growth data
    ├── salary_benchmarks.csv  # Compensation standards
    └── skill_requirements.csv # Role-skill mappings
```

---

## 🎓 Use Cases

### For Students
- Compare internship opportunities
- Understand skill requirements
- Project long-term career paths

### For Professionals
- Evaluate job offers objectively
- Balance competing priorities
- Identify skill gaps

### For Career Switchers
- Discover transferable skills
- Find matching opportunities
- Assess retraining needs

---

## 🔬 Academic Context

This project demonstrates:
- **AI/ML:** NLP, decision algorithms, recommendation systems
- **Software Engineering:** Modular design, clean architecture
- **Data Science:** Statistical analysis, normalization, visualization
- **UX Design:** Cognitive load reduction, user-centered design
- **Research:** MCDM literature, domain analysis

---

## 🤝 Contributing

Contributions welcome! Please:
1. Fork the repository
2. Create a feature branch
3. Commit your changes
4. Open a Pull Request

---

## 📄 License

This project is licensed under the MIT License.

---

## 👥 Author

**Stuti Dhawan** - Computer Science Student  
GitHub: [@Stuti-Dhawan](https://github.com/Stuti-Dhawan)

---

## 🙏 Acknowledgments

- Multi-criteria decision theory research
- Open-source data from Kaggle
- Streamlit community
- Academic mentors

---

## 📚 References

1. Hwang, C. L., & Yoon, K. (1981). *Multiple Attribute Decision Making*
2. Saaty, T. L. (1980). *The Analytic Hierarchy Process*
3. Velasquez, M., & Hester, P. T. (2013). *An Analysis of MCDM Methods*

---

<div align="center">
  <strong>Built with ❤️ using AI & Decision Science</strong>
  <br>
  <sub>🦉 Helping you make wise career decisions</sub>
</div>