import streamlit as st
import pandas as pd
import numpy as np
from decision_engine import DecisionEngine
import plotly.graph_objects as go
import plotly.express as px

# Page configuration
st.set_page_config(
    page_title="Cognify - AI Career Decision Assistant",
    page_icon="🦉",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS for dark theme and professional look
st.markdown("""
<style>
    .main {
        background-color: #0e1117;
        color: #fafafa;
    }
    .stButton>button {
        background-color: #2e75b6;
        color: white;
        border-radius: 8px;
        border: none;
        padding: 10px 24px;
        font-weight: 600;
    }
    .stButton>button:hover {
        background-color: #1a5490;
    }
    h1 {
        color: #5b9bd5;
        font-family: 'Arial', sans-serif;
    }
    h2, h3 {
        color: #2e75b6;
    }
    .metric-card {
        background-color: #1e1e1e;
        padding: 20px;
        border-radius: 10px;
        border-left: 4px solid #2e75b6;
        margin: 10px 0;
    }
    .info-box {
        background-color: #1a2332;
        padding: 15px;
        border-radius: 8px;
        border-left: 3px solid #5b9bd5;
        margin: 10px 0;
    }
    .mascot {
        font-size: 48px;
        text-align: center;
        margin: 20px 0;
    }
    /* Hide Streamlit branding */
    #MainMenu {visibility: hidden;}
    footer {visibility: hidden;}
    header {visibility: hidden;}
    /* Hide Deploy button */
    .stDeployButton {display: none;}
    /* Hide hamburger menu (three dots) */
    button[kind="header"] {display: none;}
</style>
""", unsafe_allow_html=True)

# Initialize session state
if 'step' not in st.session_state:
    st.session_state.step = 0
if 'user_profile' not in st.session_state:
    st.session_state.user_profile = {}
if 'preferences' not in st.session_state:
    st.session_state.preferences = {}
if 'results' not in st.session_state:
    st.session_state.results = None

# Initialize Decision Engine
@st.cache_resource
def load_engine():
    return DecisionEngine()

engine = load_engine()

# Mascot helper function
def show_mascot_message(message, emotion="neutral"):
    mascot_icons = {
        "happy": "😊",
        "thinking": "🤔",
        "excited": "🎉",
        "supportive": "💪",
        "neutral": "🦉"
    }
    st.markdown(f"""
    <div class="info-box">
        <div style="display: flex; align-items: center;">
            <div style="font-size: 32px; margin-right: 15px;">{mascot_icons.get(emotion, "🦉")}</div>
            <div style="flex: 1;"><em>{message}</em></div>
        </div>
    </div>
    """, unsafe_allow_html=True)

# Header with Owl - Perfectly Centered
col_left, col_center, col_right = st.columns([2, 1, 2])
with col_center:
    st.image("owl.png", width=150)

# Add some spacing
st.markdown("<br>", unsafe_allow_html=True)
    
st.markdown("<h1 style='text-align: center; color: #5b9bd5; margin-bottom: 10px;'>Cognify - AI Career Decision Assistant</h1>", unsafe_allow_html=True)
st.markdown("<p style='text-align: center; font-style: italic; color: #888; margin-top: 0px;'>Making informed career decisions through intelligent analysis</p>", unsafe_allow_html=True)

# Add spacing before progress bar
st.markdown("<br>", unsafe_allow_html=True)

# Progress indicator
progress = st.session_state.step / 4
st.progress(progress)

# Sidebar
with st.sidebar:
    st.header("Navigation")
    steps = ["👤 Profile", "⚙️ Preferences", "📊 Analysis", "📈 Results"]
    for idx, step_name in enumerate(steps):
        if idx == st.session_state.step:
            st.markdown(f"**▶ {step_name}**")
        else:
            st.markdown(f"　 {step_name}")
    
    st.markdown("---")
    st.markdown("### About Cognify")
    st.markdown("""
    Cognify uses advanced AI techniques to help you make informed career decisions:
    
    - 🎯 Multi-criteria decision analysis
    - 📊 Market trend insights
    - 🔍 Skill compatibility matching
    - 📈 Long-term growth projection
    - ⚖️ Transparent, explainable recommendations
    """)

# Step 0: Profile Building
if st.session_state.step == 0:
    st.header("Step 1: Build Your Profile")
    show_mascot_message("Let's start by understanding your background. This helps me provide personalized recommendations!", "happy")
    
    col1, col2 = st.columns(2)
    
    with col1:
        education = st.selectbox(
            "Highest Education",
            ["Bachelor's", "Master's", "PhD", "Diploma", "High School"]
        )
        
        experience = st.number_input(
            "Years of Experience",
            min_value=0,
            max_value=50,
            value=2,
            step=1
        )
        
        current_role = st.text_input(
            "Current/Target Role",
            placeholder="e.g., Software Engineer, Data Analyst"
        )
    
    with col2:
        skills = st.text_area(
            "Your Skills (comma-separated)",
            placeholder="e.g., Python, Machine Learning, SQL, Communication",
            height=100
        )
        
        location_pref = st.selectbox(
            "Location Preference",
            ["Bangalore", "Mumbai", "Delhi", "Pune", "Hyderabad", "Chennai", "Remote", "No Preference"]
        )
    
    if st.button("Next: Set Preferences ➡️"):
        if current_role and skills:
            st.session_state.user_profile = {
                'education': education,
                'experience': experience,
                'current_role': current_role,
                'skills': [s.strip() for s in skills.split(',')],
                'location_preference': location_pref
            }
            st.session_state.step = 1
            st.rerun()
        else:
            st.error("Please fill in your current/target role and skills.")

# Step 1: Preferences
elif st.session_state.step == 1:
    st.header("Step 2: What Matters Most to You?")
    show_mascot_message("Everyone has different priorities. Let's customize the analysis to match yours!", "thinking")
    
    st.markdown("### Adjust the importance of each factor:")
    
    salary_weight = st.slider(
        "💰 Salary & Compensation",
        min_value=0,
        max_value=100,
        value=70,
        help="How important is salary to you?"
    )
    
    growth_weight = st.slider(
        "📈 Career Growth & Learning",
        min_value=0,
        max_value=100,
        value=80,
        help="How much do you value long-term career growth?"
    )
    
    stability_weight = st.slider(
        "🛡️ Job Stability & Security",
        min_value=0,
        max_value=100,
        value=60,
        help="How important is job security to you?"
    )
    
    wlb_weight = st.slider(
        "⚖️ Work-Life Balance",
        min_value=0,
        max_value=100,
        value=70,
        help="How important is work-life balance?"
    )
    
    skill_weight = st.slider(
        "🎯 Skill Match & Interest",
        min_value=0,
        max_value=100,
        value=75,
        help="How important is matching your existing skills?"
    )
    
    total = salary_weight + growth_weight + stability_weight + wlb_weight + skill_weight
    
    # Warning if weights are very imbalanced
    if max([salary_weight, growth_weight, stability_weight, wlb_weight, skill_weight]) > 90:
        show_mascot_message(
            "I notice you're heavily prioritizing one factor. While that's okay, consider reviewing other factors too for a balanced decision!",
            "supportive"
        )
    
    st.info(f"Total weight: {total} (Weights will be normalized automatically)")
    
    col1, col2 = st.columns(2)
    with col1:
        if st.button("⬅️ Back to Profile"):
            st.session_state.step = 0
            st.rerun()
    
    with col2:
        if st.button("Next: Analyze Options ➡️"):
            st.session_state.preferences = {
                'salary': salary_weight / total,
                'growth': growth_weight / total,
                'stability': stability_weight / total,
                'work_life_balance': wlb_weight / total,
                'skill_match': skill_weight / total
            }
            st.session_state.step = 2
            st.rerun()

# Step 2: Analysis
elif st.session_state.step == 2:
    st.header("Step 3: Finding Best Matches")
    show_mascot_message("Analyzing opportunities based on your profile and preferences...", "excited")
    
    with st.spinner("🔍 Searching through job database..."):
        # Get top matches
        results = engine.analyze_jobs(
            st.session_state.user_profile,
            st.session_state.preferences
        )
        st.session_state.results = results
    
    st.success(f"✅ Found {len(results)} matching opportunities!")
    
    # Show preview
    st.markdown("### Top 5 Matches Preview")
    preview_df = results.head(5)[['Job_Title', 'Company', 'Final_Score', 'Location']]
    preview_df['Final_Score'] = preview_df['Final_Score'].round(2)
    st.dataframe(preview_df, use_container_width=True, hide_index=True)
    
    col1, col2 = st.columns(2)
    with col1:
        if st.button("⬅️ Back to Preferences"):
            st.session_state.step = 1
            st.rerun()
    
    with col2:
        if st.button("View Detailed Results ➡️"):
            st.session_state.step = 3
            st.rerun()

# Step 3: Results
elif st.session_state.step == 3:
    st.header("Step 4: Your Personalized Recommendations")
    show_mascot_message("Here are your top career opportunities, ranked and explained!", "excited")
    
    results = st.session_state.results
    
    # Metrics
    col1, col2, col3, col4 = st.columns(4)
    
    with col1:
        st.metric("Top Match Score", f"{results.iloc[0]['Final_Score']:.2f}")
    with col2:
        avg_salary = results.head(10)['Salary_INR'].mean()
        st.metric("Avg Salary (Top 10)", f"₹{avg_salary/100000:.1f}L")
    with col3:
        avg_growth = results.head(10)['Growth_Rate'].mean()
        st.metric("Avg Growth Rate", f"{avg_growth*100:.0f}%")
    with col4:
        st.metric("Decision Confidence", "High 🎯")
    
    # Top 10 Rankings
    st.markdown("### 🏆 Top 10 Recommended Opportunities")
    
    top_10 = results.head(10).copy()
    top_10['Rank'] = range(1, 11)
    top_10['Salary (Lakhs)'] = (top_10['Salary_INR'] / 100000).round(1)
    
    display_df = top_10[['Rank', 'Job_Title', 'Company', 'Salary (Lakhs)', 
                         'Final_Score', 'Growth_Rate', 'Stability_Score', 
                         'Work_Life_Balance', 'Location']]
    display_df.columns = ['Rank', 'Role', 'Company', 'Salary (₹L)', 
                          'Score', 'Growth', 'Stability', 'Work-Life', 'Location']
    
    st.dataframe(
        display_df.style.background_gradient(subset=['Score'], cmap='Blues'),
        use_container_width=True,
        hide_index=True
    )
    
    # Radar Chart for Top 3
    st.markdown("### 📊 Detailed Comparison: Top 3 Options")
    
    top_3 = results.head(3)
    
    fig = go.Figure()
    
    categories = ['Salary', 'Growth', 'Stability', 'Work-Life', 'Skill Match']
    
    for idx, row in top_3.iterrows():
        values = [
            row['Salary_Score'],
            row['Growth_Rate'],
            row['Stability_Score'],
            row['Work_Life_Balance'],
            row['Skill_Match_Score']
        ]
        values.append(values[0])  # Close the loop
        
        fig.add_trace(go.Scatterpolar(
            r=values,
            theta=categories + [categories[0]],
            fill='toself',
            name=f"{row['Job_Title']} - {row['Company']}"
        ))
    
    fig.update_layout(
        polar=dict(
            radialaxis=dict(visible=True, range=[0, 1])
        ),
        showlegend=True,
        title="Multi-Criteria Comparison",
        template="plotly_dark"
    )
    
    st.plotly_chart(fig, use_container_width=True)
    
    # Detailed Explanation for Top Choice
    st.markdown("### 🎯 Why This is Your Best Match")
    
    top_job = results.iloc[0]
    
    explanation = engine.generate_explanation(
        top_job,
        st.session_state.preferences,
        st.session_state.user_profile
    )
    
    st.markdown(f"""
    <div class="metric-card">
        <h3>{top_job['Job_Title']} at {top_job['Company']}</h3>
        <p><strong>Overall Score: {top_job['Final_Score']:.2f}/1.00</strong></p>
        <hr>
        {explanation}
    </div>
    """, unsafe_allow_html=True)
    
    # Pros and Cons
    col1, col2 = st.columns(2)
    
    with col1:
        st.markdown("#### ✅ Strengths")
        pros = []
        if top_job['Salary_Score'] > 0.7:
            pros.append(f"Competitive salary (₹{top_job['Salary_INR']/100000:.1f}L)")
        if top_job['Growth_Rate'] > 0.7:
            pros.append(f"Strong growth potential ({top_job['Growth_Rate']*100:.0f}%)")
        if top_job['Stability_Score'] > 0.8:
            pros.append("High job stability")
        if top_job['Work_Life_Balance'] > 0.7:
            pros.append("Good work-life balance")
        if top_job['Skill_Match_Score'] > 0.8:
            pros.append("Excellent skill alignment")
        
        for pro in pros:
            st.markdown(f"- {pro}")
    
    with col2:
        st.markdown("#### ⚠️ Considerations")
        cons = []
        if top_job['Salary_Score'] < 0.6:
            cons.append("Salary below market average")
        if top_job['Growth_Rate'] < 0.6:
            cons.append("Limited growth indicators")
        if top_job['Stability_Score'] < 0.7:
            cons.append("Moderate job security")
        if top_job['Work_Life_Balance'] < 0.6:
            cons.append("May have work-life balance challenges")
        if not cons:
            cons.append("No major concerns identified! ✨")
        
        for con in cons:
            st.markdown(f"- {con}")
    
    # Trade-off Analysis
    st.markdown("### 🔄 What If You Changed Your Priorities?")
    
    scenario = st.selectbox(
        "Select a scenario to explore:",
        [
            "What if I prioritized salary more?",
            "What if I valued work-life balance more?",
            "What if growth was my top priority?",
            "What if I wanted maximum stability?"
        ]
    )
    
    if scenario == "What if I prioritized salary more?":
        show_mascot_message(
            "If salary becomes your top priority, some high-growth startups might rank higher, even if they have slightly lower stability scores.",
            "thinking"
        )
    elif scenario == "What if I valued work-life balance more?":
        show_mascot_message(
            "Prioritizing work-life balance might elevate companies known for better work culture, possibly at a trade-off with aggressive growth rates.",
            "thinking"
        )
    elif scenario == "What if growth was my top priority?":
        show_mascot_message(
            "Focusing on growth might favor emerging tech roles and startups with higher learning curves, even if initial compensation is moderate.",
            "thinking"
        )
    else:
        show_mascot_message(
            "Prioritizing stability would favor established companies and government sectors, though they might offer slower growth trajectories.",
            "thinking"
        )
    
    # Export option
    st.markdown("### 📥 Export Your Results")
    
    col1, col2, col3 = st.columns(3)
    
    with col1:
        if st.button("⬅️ Start New Analysis"):
            st.session_state.step = 0
            st.session_state.user_profile = {}
            st.session_state.preferences = {}
            st.session_state.results = None
            st.rerun()
    
    with col2:
        csv = results.to_csv(index=False)
        st.download_button(
            label="📊 Download Full Results (CSV)",
            data=csv,
            file_name="cognify_results.csv",
            mime="text/csv"
        )
    
    with col3:
        st.markdown("[📚 Learn More About MCDM](#)")

# Footer
st.markdown("---")
st.markdown("""
<div style="text-align: center; color: #888; padding: 20px;">
    <p>Cognify v1.0 | Built with ❤️ using AI & Decision Science</p>
    <p style="font-size: 12px;">This tool provides recommendations based on available data and your preferences. 
    Final career decisions should consider additional personal factors.</p>
</div>
""", unsafe_allow_html=True)
