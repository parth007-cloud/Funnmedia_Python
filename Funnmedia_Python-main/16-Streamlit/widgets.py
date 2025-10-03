import streamlit as st
import pandas as pd

st.title("Streamlit Text Input")

name = st.text_input("Enter your name:")
if name:
    st.write(f"Hello {name}")

age = st.slider("Select your age:", 0,100,20)
st.write(f"Your age is: {age}")

options = ["Python", "Java", "C++", "R"]
choice =  st.selectbox("Which are the Programming Language you like?", options)
st.write(f"You Selected: {choice}")


data = {
    "Name" : ["Aryan","Hemal","Nishil","Bhavin"],
    "Age" : ["20","25","18","23"],
    "City" : ["Bhavnaagr","Anand","Gota","Chandalodiya"]
}

df = pd.DataFrame(data)
st.write("Data Frame:", df)


uploaded_file = st.file_uploader("Choose a file", type=["csv", "xlsx"])

if uploaded_file is not None:
    if uploaded_file.name.endswith('.csv'):
        df = pd.read_csv(uploaded_file)
    elif uploaded_file.name.endswith('.xlsx'):
        df = pd.read_excel(uploaded_file)
    st.write("Data Frame from Uploaded File:", df)
