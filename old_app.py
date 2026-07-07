import streamlit as st
import pandas as pd
import os

st.set_page_config(page_title="Student Resource Map", page_icon="🎓")

st.title("🎓 Student Resource Map")

st.header("Add a Resource")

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

        st.success("Resource Added Successfully!")

    else:
        st.warning("Please fill all fields.")

st.header("Available Resources")

try:
    df = pd.read_csv("resources.csv")

    st.dataframe(
        df,
        use_container_width=True
    )

except FileNotFoundError:
    st.info("No resources have been added yet.")