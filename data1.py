import streamlit as st
import pandas as pd
#import matplotlib as plt
import matplotlib as plt

st.title('Student Performance Analysis')
st.write("Upload a CSV file containing student performance data.")

uploaded_file = st.file_uploader("Choose File:CSV", type=["csv"])
if uploaded_file is not None:
    data = pd.read_csv(uploaded_file)
    st.write("Sub Header:")
    df = st.dataframe(data.head())

    if 'Score' in data.columns:
        st.write("Score Distribution:")
        plt.figure(figsize=(10, 5))
        plt.hist(data['Score'], bins=20, color='skyblue', edgecolor='black')
        plt.title('Distribution of Scores')
        plt.xlabel('Score')
        plt.ylabel('Number of Students')
        st.pyplot(plt)
    else:
        st.write("The uploaded CSV does not contain a 'Score' column.")
