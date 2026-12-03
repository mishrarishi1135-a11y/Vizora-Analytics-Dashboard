import streamlit as st

st.title(" My First App")
st.write("Hello, Students welcome to my live classes of Python and AI")
# input widgets --> for taking dynamic data from user input.
name = st.text_input("Enter your name: ")
age = st.slider("Enter your age: ",10, 50)   # Here 10 to 50 is a range of age.

if st.button("Submit"):
    st.write(f"Hello, {name}, you are {age} years old.")

# display data in streamlit using pandas.
import pandas as pd
df = pd.DataFrame({
    "Name": ["Riya","Aman"],
    "Marks":[90,85]
})
st.dataframe(df)