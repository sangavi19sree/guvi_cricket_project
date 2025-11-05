import streamlit as st
import requests
import pandas as pd
from concurrent.futures import ThreadPoolExecutor

# ====== Streamlit Page Setup ======
st.set_page_config(page_title="Cricbuzz LiveStats", layout="wide")

# ====== Global Cache Function ======
@st.cache_data(ttl=60)  # cache for 60 seconds
def fetch_api_data(url, headers):
    try:
        response = requests.get(url, headers=headers, timeout=10)
        if response.status_code == 200:
            return response.json()
        else:
            st.warning(f"⚠️ API Error: {response.status_code} for {url}")
            return None
    except Exception as e:
        st.error(f"❌ Error fetching data from {url}: {e}")
        return None


def main():
    # ===== HEADER =====
    st.markdown("<h2 style='color:#1E3A8A;'>🏏 Cricbuzz LiveStats Dashboard</h2>", unsafe_allow_html=True)
    st.markdown("<h4 style='color:#2563EB;'>All-in-One Cricket Analytics Platform</h4>", unsafe_allow_html=True)
    st.markdown("""
        <p style='font-size:15px; color:#374151;'>
        🌟 Welcome to <b>Cricbuzz LiveStats</b> — get real-time cricket insights, player stats, and analytics!  
        Use the sidebar to explore different modules 👈
        </p>
    """, unsafe_allow_html=True)

    # ===== API CONFIG =====
    headers = {
        "x-rapidapi-key": "9521626bb3msh788f3838966ea12p1a0902jsn07488a59e2c4",
        "x-rapidapi-host": "cricbuzz-cricket.p.rapidapi.com"
    }

    urls = {
        "upcoming": "https://cricbuzz-cricket.p.rapidapi.com/matches/v1/upcoming",
        "recent": "https://cricbuzz-cricket.p.rapidapi.com/matches/v1/recent",
        "trending": "https://cricbuzz-cricket.p.rapidapi.com/stats/v1/player/trending"
    }

    # ===== Parallel Fetching =====
    with st.spinner("Fetching live cricket data..."):
        with ThreadPoolExecutor() as executor:
            results = list(executor.map(lambda u: fetch_api_data(u, headers), urls.values()))

    data_upcoming, data_recent, data_trending = results

    # ===== UPCOMING MATCHES =====
    st.markdown("<h4 style='color:#059669;'>📅 Upcoming Matches</h4>", unsafe_allow_html=True)
    if data_upcoming:
        matches = []
        for match_type in data_upcoming.get("typeMatches", []):
            for series in match_type.get("seriesMatches", []):
                if "seriesAdWrapper" in series:
                    for m in series["seriesAdWrapper"].get("matches", []):
                        info = m.get("matchInfo", {})
                        team1 = info.get("team1", {}).get("teamName", "Team 1")
                        team2 = info.get("team2", {}).get("teamName", "Team 2")
                        venue = info.get("venueInfo", {}).get("ground", "Unknown Venue")
                        city = info.get("venueInfo", {}).get("city", "")
                        match_desc = info.get("matchDesc", "")
                        start_date = info.get("startDate", "N/A")
                        matches.append([team1, team2, match_desc, venue, city, start_date])

        if matches:
            df = pd.DataFrame(matches, columns=["Team 1", "Team 2", "Match", "Venue", "City", "Start Date"])
            st.dataframe(df.style.hide(axis="index"), use_container_width=True)
        else:
            st.info("No upcoming matches found.")
    else:
        st.warning("⚠️ Could not load upcoming matches.")

    # ===== RECENT MATCHES =====
    st.markdown("<h4 style='color:#7C3AED;'>🏁 Recent Matches</h4>", unsafe_allow_html=True)
    if data_recent:
        matches = []
        for match_type in data_recent.get("typeMatches", []):
            for series in match_type.get("seriesMatches", []):
                if "seriesAdWrapper" in series:
                    for m in series["seriesAdWrapper"].get("matches", []):
                        info = m.get("matchInfo", {})
                        team1 = info.get("team1", {}).get("teamName", "Team 1")
                        team2 = info.get("team2", {}).get("teamName", "Team 2")
                        venue = info.get("venueInfo", {}).get("ground", "Unknown Venue")
                        status = info.get("status", "Status Unknown")
                        matches.append([team1, team2, venue, status])

        if matches:
            df_recent = pd.DataFrame(matches, columns=["Team 1", "Team 2", "Venue", "Status"])
            st.dataframe(df_recent.style.hide(axis="index"), use_container_width=True)
        else:
            st.info("No recent matches found.")
    else:
        st.warning("⚠️ Could not load recent matches.")

    # ===== TRENDING PLAYERS =====
    st.markdown("<h4 style='color:#EA580C;'>🌟 Trending Players</h4>", unsafe_allow_html=True)
    if data_trending:
        players = data_trending.get("player", [])
        if players:
            cols = st.columns(3)
            for i, player in enumerate(players[:6]):
                with cols[i % 3]:
                    st.markdown(
                        f"<p style='font-size:14px;'><b>{player.get('name', 'Unknown')}</b><br>"
                        f"<span style='color:#6B7280;'>{player.get('teamName', '-')}</span></p>",
                        unsafe_allow_html=True,
                    )
        else:
            st.info("No trending players right now.")
    else:
        st.warning("⚠️ Could not load trending players.")
