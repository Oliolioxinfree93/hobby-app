import streamlit as st
import random

# 1. Our Data Store (Dictionary)
hobby_data = {
    "Coding": [
        "Build a simple weather app using an API",
        "Automate a boring task with a Python script",
        "Refactor an old project to use Type Hinting"
    ],
    "Cooking": [
        "Master the art of a French Omelette",
        "Make your own fermented hot sauce",
        "Bake a loaf of sourdough bread"
    ],
    "Gaming": [
        "Try a speedrun of your favorite indie game",
        "Organize a digital game night with friends",
        "Explore a genre you usually ignore"
    ]
}

# 2. The App UI
st.set_page_config(page_title="Hobby Helper", page_icon="💡")
st.title("💡 Hobby Idea Generator")
st.subheader("Turn your hobby into your next project!")

# 3. User Input (Selectbox)
user_hobby = st.selectbox("Select a hobby you enjoy:", list(hobby_data.keys()))

# 4. Logic & Output
if st.button("Generate an Idea"):
    # Access the list based on the dictionary key
    options = hobby_data[user_hobby]

    # Use random.choice to pick one element from the list
    suggestion = random.choice(options)

    # Visual feedback
    st.info(f"Your mission: **{suggestion}**")
    st.balloons()