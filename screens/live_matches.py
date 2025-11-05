import streamlit as st
import requests

def main():
    st.title("📡 Cricbuzz Live Match Dashboard")
    st.subheader("🌐 Select a Match")

    url = "https://cricbuzz-cricket.p.rapidapi.com/matches/v1/live"
    headers = {
        "x-rapidapi-key": "9521626bb3msh788f3838966ea12p1a0902jsn07488a59e2c4",  # Replace if needed
        "x-rapidapi-host": "cricbuzz-cricket.p.rapidapi.com"
    }

    try:
        response = requests.get(url, headers=headers)
        if response.status_code == 200:
            data = response.json()

            matches = []
            for series in data.get("typeMatches", []):
                for match in series.get("seriesMatches", []):
                    if "seriesAdWrapper" in match:
                        for inner in match["seriesAdWrapper"].get("matches", []):
                            matches.append(inner.get("matchInfo", {}))

            if matches:
                match_names = [
                    f"{m.get('team1', {}).get('teamName', 'Team1')} vs {m.get('team2', {}).get('teamName', 'Team2')} - {m.get('matchDesc', '')}"
                    for m in matches
                ]

                selected_match = st.selectbox("Available Matches:", match_names)
                match_data = matches[match_names.index(selected_match)]

                col1, col2 = st.columns([2, 1])
                with col1:
                    st.markdown(f"### 🏏 {selected_match}")
                    st.write(f"**Match:** {match_data.get('matchDesc', '-')}")
                    st.write(f"**Format:** {match_data.get('matchFormat', '-')}")
                    st.write(f"**Venue:** {match_data.get('venueInfo', {}).get('ground', '-')}")
                    st.write(f"**City:** {match_data.get('venueInfo', {}).get('city', '-')}")

            else:
                st.warning("No live matches available right now.")
        else:
            st.error(f"API Error: {response.status_code}")

    except Exception as e:
        st.error(f" Failed to fetch data: {e}")
