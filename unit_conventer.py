import streamlit as st

st.title("Kilometer to Miles Converter")

km = st.number_input("Enter kilometers")

miles = km * 0.621371

st.write("Miles:", miles)