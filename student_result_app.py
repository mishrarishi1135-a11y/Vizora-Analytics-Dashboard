import streamlit as st
st.title("Student Result App")

name = st.text_input("Enter Name: ")
marks = st.number_input("Enter Marks: ")
if st.button("Show Result"):
    if marks > 50:
        st.success(f"{name} passed ")

    else:
        st.error(f"{name} Failed")