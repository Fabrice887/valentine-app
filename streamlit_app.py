import streamlit as st
import random
from datetime import date

# Page setup
st.set_page_config(
    page_title="Valentine Day",
    page_icon="💜",
    layout="centered"
)

# Custom CSS (purple theme)
st.markdown("""
<style>
body {
    background-color: #f5e6ff;
}
h1, h2, h3 {
    color: #6a0dad;
    text-align: center;
}
.stButton>button {
    background-color: #8e44ad;
    color: white;
    border-radius: 12px;
    height: 3em;
    width: 100%;
    font-size: 18px;
}
.stButton>button:hover {
    background-color: #732d91;
}
</style>
""", unsafe_allow_html=True)

# Session state
if "answered" not in st.session_state:
    st.session_state.answered = False
if "tries" not in st.session_state:
    st.session_state.tries = 0

# Countdown
valentine_date = date(date.today().year, 2, 14)
today = date.today()

if today > valentine_date:
    valentine_date = date(date.today().year + 1, 2, 14)

days_left = (valentine_date - today).days

# Title
st.markdown(f"<h1>Hey Princess</h1>", unsafe_allow_html=True)
st.markdown(
    "<h3>Valentine’s Day is coming…</h3>",
    unsafe_allow_html=True
)

# Countdown display
st.markdown(
    f"<h2>⏳ {days_left} days left until Valentine’s Day </h2>",
    unsafe_allow_html=True
)

st.write("")

# Main question
st.markdown(
    f"<h2>Will you be my Valentine? 💘</h2>",
    unsafe_allow_html=True
)

st.write("")

# Buttons
col1, col2 = st.columns(2)

with col1:
    if st.button("YES "):
        st.session_state.answered = True

with col2:
    if st.button("NO "):
        st.session_state.tries += 1

# Responses
if st.session_state.answered:
    st.success(f"YAY!!!I can’t wait to spend Valentine’s Day with you ")
    st.balloons()

elif st.session_state.tries > 0:
    messages = [
        "Wap trip pa vre?",
        "Ou genle serye?",
        "Peze YES lan non ",
        "Ou santiw ap byen pase wi pa vre?",
        "Kontinye konsa",
    ]
    st.warning(random.choice(messages))
