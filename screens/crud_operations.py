import streamlit as st
import sqlite3

def main():
    st.title("🛠️ Player CRUD Operations")

    conn = sqlite3.connect("cricbuzz.db")
    tab1, tab2, tab3 = st.tabs(["➕ Add Player", "✏️ Update Player", "❌ Delete Player"])

    with tab1:
        name = st.text_input("Player Name")
        role = st.text_input("Role")
        if st.button("Add Player"):
            if name and role:
                conn.execute("INSERT INTO players (name, role) VALUES (?, ?)", (name, role))
                conn.commit()
                st.success(f"✅ Player {name} added successfully!")

    with tab2:
        pid = st.number_input("Player ID", min_value=1, step=1)
        new_role = st.text_input("New Role")
        if st.button("Update Player"):
            conn.execute("UPDATE players SET role=? WHERE id=?", (new_role, pid))
            conn.commit()
            st.success(f"🔁 Player ID {pid} updated successfully!")

    with tab3:
        pid_del = st.number_input("Enter Player ID to Delete", min_value=1, step=1)
        if st.button("Delete Player"):
            conn.execute("DELETE FROM players WHERE id=?", (pid_del,))
            conn.commit()
            st.success(f"🗑️ Player ID {pid_del} deleted successfully!")

    conn.close()
