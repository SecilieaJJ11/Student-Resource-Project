import streamlit as st
import pandas as pd
import os

# ---------------- PAGE SETTINGS ----------------
st.set_page_config(
    page_title="Student Resource Map",
    page_icon="🎓",
    layout="wide"
)

# ---------------- SIDEBAR ----------------
st.sidebar.title("🎓 Student Resource Map")

page = st.sidebar.selectbox(
    "Choose a Module",
    [
        "Home",
        "Resources",
        "Lost & Found",
        "Food Availability",
        "Events",
        "Study Rooms"
    ]
)

# ---------------- HOME ----------------
if page == "Home":

    st.title("🎓 Student Resource Map")

    st.markdown("""
    Welcome to the Student Resource Map!

    This platform helps students access important campus resources in one place.

    ### Features
    - 📚 Resource Directory
    - 🔍 Lost & Found
    - 🍽 Food Availability
    - 📅 Campus Events
    - 🏫 Study Room Availability
    """)

# ---------------- RESOURCES ----------------
elif page == "Resources":

    st.title("📚 Resource Directory")

    st.subheader("Add a Resource")

    name = st.text_input("Resource Name")

    category = st.selectbox(
        "Category",
        ["Study Space", "Food", "Lab", "Sports", "Club"]
    )

    location = st.text_input("Location")

    description = st.text_area("Description")

    if st.button("Add Resource"):

        if name and location and description:

            new_data = pd.DataFrame({
                "Name": [name],
                "Category": [category],
                "Location": [location],
                "Description": [description]
            })

            file_exists = os.path.isfile("resources.csv")

            new_data.to_csv(
                "resources.csv",
                mode="a",
                header=not file_exists,
                index=False
            )

            st.success("✅ Resource Added Successfully!")

        else:
            st.warning("⚠ Please fill all fields.")

    st.subheader("Available Resources")

    try:
        df = pd.read_csv("resources.csv")
        st.dataframe(df, use_container_width=True)

    except FileNotFoundError:
        st.info("No resources added yet.")

# ---------------- LOST & FOUND ----------------
elif page == "Lost & Found":

    st.title("🔍 Lost & Found")

    item = st.text_input("Item Name")

    location = st.text_input("Location Found")

    contact = st.text_input("Contact Number")

    if st.button("Report Item"):

        if item and location and contact:

            data = pd.DataFrame({
                "Item": [item],
                "Location": [location],
                "Contact": [contact]
            })

            file_exists = os.path.isfile("lost_found.csv")

            data.to_csv(
                "lost_found.csv",
                mode="a",
                header=not file_exists,
                index=False
            )

            st.success("✅ Item Reported Successfully!")

        else:
            st.warning("⚠ Please fill all fields.")

    st.subheader("Reported Items")

    try:
        df = pd.read_csv("lost_found.csv")
        st.dataframe(df, use_container_width=True)

    except FileNotFoundError:
        st.info("No items reported yet.")

# ---------------- FOOD AVAILABILITY ----------------
elif page == "Food Availability":

    st.title("🍽 Food Availability")

    food_data = pd.DataFrame({
        "Food Item": [
            "Idli",
            "Dosa",
            "Pongal",
            "Meals",
            "Sandwich"
        ],
        "Status": [
            "Available",
            "Available",
            "Available",
            "Out of Stock",
            "Available"
        ]
    })

    st.dataframe(food_data, use_container_width=True)

# ---------------- EVENTS ----------------
elif page == "Events":

    st.title("📅 Upcoming Events")

    event_data = pd.DataFrame({
        "Event": [
            "Hackathon",
            "Sports Day",
            "Cultural Fest",
            "Tech Symposium"
        ],
        "Date": [
            "15 June",
            "20 June",
            "30 June",
            "10 July"
        ],
        "Venue": [
            "Auditorium",
            "Ground",
            "Main Stage",
            "Seminar Hall"
        ]
    })

    st.dataframe(event_data, use_container_width=True)

# ---------------- STUDY ROOMS ----------------
elif page == "Study Rooms":

    st.title("🏫 Study Room Availability")

    room_data = pd.DataFrame({
        "Room": [
            "A101",
            "A102",
            "B201",
            "B202",
            "C301"
        ],
        "Status": [
            "Available",
            "Occupied",
            "Available",
            "Occupied",
            "Available"
        ]
    })

    st.dataframe(room_data, use_container_width=True)