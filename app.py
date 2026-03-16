import streamlit as st

st.title("PIN Verification App")

# Set correct PIN
correct_pin = "1234"

# User input
pin = st.text_input("Enter your PIN", type="password")

# Verify button
if st.button("Submit"):
    if pin == correct_pin:
        st.success("Access Granted")
    else:
        st.error("Incorrect PIN")