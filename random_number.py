import streamlit as st
import random

st.title("Number Guessing Game")

number = random.randint(1, 10)
guess = st.number_input("Guess a number between 1 and 10", 1, 10)

if st.button("Check"):
    if guess == number:
        st.success("Correct")
    else:
        st.error(f"Wrong! The number was {number}")