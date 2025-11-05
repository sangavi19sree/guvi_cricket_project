import streamlit as st
from screens import home, live_matches, sql_analytics, crud_operations, top_stats

st.set_page_config(page_title="🏏 Cricbuzz LiveStats", layout="wide")

# Sidebar Styling
st.markdown("""
    <style>
    [data-testid="stSidebar"] {
        background-color: #f8f9fa;
        color: #111;
    }
    </style>
""", unsafe_allow_html=True)

# Sidebar Navigation
st.sidebar.title("🏏 Cricket Dashboard")
page = st.sidebar.selectbox(
    "Choose a page:",
    ["🏠 Home", "📺 Live Scores", "📊 Top Stats", "🧮 SQL Analytics", "🛠️ CRUD Operations"]
)

st.sidebar.markdown("### Live Scores Page:")
st.sidebar.info("""
- Real-time match data  
- Detailed scorecards  
- Series information  
- Interactive match selection
""")

# Navigation
if page == "🏠 Home":
    home.main()
elif page == "📺 Live Scores":
    live_matches.main()
elif page == "📊 Top Stats":
    top_stats.main()
elif page == "🧮 SQL Analytics":
    sql_analytics.main()
else:
    crud_operations.main()
