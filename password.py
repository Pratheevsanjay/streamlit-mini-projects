import streamlit as st

st.title("Password Strength Checker")

password = st.text_input("Enter password", type="password")

if password:
    if len(password) < 6:
        st.error("Weak Password")
    elif len(password) < 10:
        st.warning("Medium Password")
    else:
        st.success("Strong Password")