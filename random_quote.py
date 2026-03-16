import streamlit as st
import random

st.title("Random Quote Generator")

quotes = [
    "Believe in yourself",
    "Never stop learning",
    "Success comes with effort",
    "Stay positive",
    "Work hard dream big"
]

if st.button("Generate Quote"):
    st.write(random.choice(quotes))