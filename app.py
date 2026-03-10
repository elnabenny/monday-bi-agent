import streamlit as st
from monday_api import fetch_board

st.title("Monday.com Business Intelligence Agent")

board_id = st.text_input("Board ID")

if st.button("Fetch Data"):

    data = fetch_board(board_id)

    items = data["data"]["boards"][0]["items_page"]["items"]

    st.write("Total Work Orders:", len(items))

    active = 0
    completed = 0
    stuck = 0

    for item in items:
        for col in item["column_values"]:

            if col["column"]["title"] == "Status":

                if col["text"] == "Working on it":
                    active += 1

                elif col["text"] == "Done":
                    completed += 1

                elif col["text"] == "Stuck":
                    stuck += 1

    st.write("Active Work Orders:", active)
    st.write("Completed Work Orders:", completed)
    st.write("Stuck Work Orders:", stuck)

    st.subheader("Business Summary")

    st.write(f"Total projects: {len(items)}")
    st.write(f"Active projects: {active}")
    st.write(f"Completed projects: {completed}")
    st.write(f"Stuck projects: {stuck}")