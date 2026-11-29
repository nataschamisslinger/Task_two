import streamlit as st

st.header("I would like to guess something")
if st.button("Click here please"):
    st.balloons()
    st.success("YEYYYYYYYYY")

if st.button("don't click here please"):
    st.error("I told you not to click!!!!!!!")

