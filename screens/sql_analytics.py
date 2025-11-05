import streamlit as st
import pandas as pd
import requests
from utils.db_connection import get_connection

def main():
    st.title("🧮 SQL Analytics")
    st.write("Run SQL-like queries and view real-time cricket data")

    conn = get_connection()

    # --- SQL Query Textbox ---
    query = st.text_area("Enter your SQL Query:", "SELECT * FROM players_master;")

    if st.button("Run Query"):
        query_lower = query.strip().lower()

        # Case 1: When user queries players_master → call Cricbuzz API directly
        if "select" in query_lower and "from players_master" in query_lower:
            try:
                url = "https://cricbuzz-cricket.p.rapidapi.com/teams/v1/2/players"
                headers = {
                    "x-rapidapi-key": "9521626bb3msh788f3838966ea12p1a0902jsn07488a59e2c4",
                    "x-rapidapi-host": "cricbuzz-cricket.p.rapidapi.com"
                }

                response = requests.get(url, headers=headers)
                if response.status_code == 200:
                    data = response.json()
                    players = data.get("player", [])

                    if players:
                        df_players = pd.DataFrame([
                            {
                                "Player ID": p.get("id"),
                                "Name": p.get("name"),
                                "Role": p.get("role", "Unknown"),
                                "Batting Style": p.get("battingStyle", "-"),
                                "Bowling Style": p.get("bowlingStyle", "-")
                            }
                            for p in players
                        ])
                        st.dataframe(df_players.style.hide(axis="index"), use_container_width=True)
                    else:
                        st.warning("No player data available right now.")
                else:
                    st.error(f"API Error: {response.status_code}")

            except Exception as e:
                st.error(f"❌ Error fetching data: {e}")

        # Case 2: Any other query → execute normally on local DB
        else:
            try:
                df = pd.read_sql(query, conn)
                st.dataframe(df.style.hide(axis="index"), use_container_width=True)
            except Exception as e:
                st.error(f"⚠️ SQL Error: {e}")

    conn.close()
