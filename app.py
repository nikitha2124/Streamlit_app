import streamlit as st
import pandas as pd
import numpy as np
import matplotlib.pyplot as plot

st.title("Hello, Streamlit")
st.write("This is your first streamlit")
st.text("Lets get started")


name = st.text_input("Enter your name:")
if st.button("Greet"):
    st.success(f"Hello,{name}!")


df = pd.DataFrame(np.random.rand(10,2),columns =['A','B'])
st.line_chart(df)
st.bar_chart(df)


st.sidebar.title("Navigation")
st.image("https://seeklogo.com/images/S/streamlit-logo-B405F7E2FC-seeklogo.com.png",caption="Streamlit")
st.video("https://youtu.be/D0D4Pa22iG0?si=NN_7mlb4D94ebaAm")


# 🗂 Move file uploader into the sidebar
uploaded_file = st.sidebar.file_uploader("Upload a CSV", type='csv')
if uploaded_file is not None:
    df = pd.read_csv(uploaded_file)
    st.success("File uploaded successfully!")
    st.dataframe(df)


    st.title("Text and Markdown Demo")
st.header("This is a header")
st.subheader("This is a subheader")
st.markdown("*Bold, *Italic, Code, [Link](https://streamlit.io)")
st.code("for i in range(5): print(i)", language="python")

st.text_input("What's your name?")
st.text_area("Write something...")
st.number_input("Pick a number",min_value=0, max_value=100)
st.slider("Choose a range", 0, 100)
st.selectbox("Select a fruit",["Apple", "Banana", "Mango"])
st.multiselect("Choose toppings", ["Cheese", "Tomato", "Olives"])
st.radio("Pick one",["Option A", "Option B"])
st.checkbox("I agree to the terms")

if st.button("Click Me"):
    st.success("Button Clicked!")

if st.checkbox("Show Details"):
    st.info("Here are more details...")

option = st.radio("Choose view", ["Show Chart", "Show Table"])
if option == "Show chart":
    st.write("Chart wouild appear here")
else:
    st.write("Table would appear here")


with st.form("Login form "):
    username=st.text_input("Username")
    password=st.text_input("Password",type="password")
    submitted=st.form_submit_button("Login")
    if submitted:
        st.success(f"Welcome,{username}!")


col1, col2 = st.columns(2)

with col1:
    st.button("Press me in column 1")
with col2:
    st.button("Press me in column 2")

audio_file = open("audio streamlit.mp3","rb")
st.audio(audio_file.read(), format="audio/mp3")


fig, ax = plot.subplots()
ax.plot([1, 2, 3],[1, 4, 9])
st.pyplot(fig)

import plotly.express as px

df = px.data.iris()
fig = px.scatter(df, x="sepal_width", y="sepal_length",)
st.plotly_chart(fig)