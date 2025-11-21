import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
 
st.title('Student Performance Analysis')
st.write('Upload a CSV File containing student data')
 
#Upload a file
uploaded_file=st.file_uploader('Choose File', type="csv")
 
if uploaded_file is not None:
    df=pd.read_csv(uploaded_file)
    st.subheader('Raw Data')
    st.dataframe(df)
 
    #line chart
    st.subheader('Line Chart of Marks')
    st.line_chart(df.set_index('Month')[['Math','Science','English']])

    #bar chart
    st.subheader('Bar Chart of Marks')  
    st.bar_chart(df.set_index('Month')[['Math','Science','English']])

    #scatter plot
    st.subheader('Scatter Plot of Marks')
    plt.figure(figsize=(10,5))
    plt.scatter(df['Math'], df['Science'], color='blue', alpha=0.5)
    plt.title('Math vs Science Marks')      
    plt.xlabel('Math Marks')
    plt.ylabel('Science Marks') 
    st.pyplot(plt)
    
    #scatter plot
    st.subheader('Scatter Plot of Marks')   
    plt.figure(figsize=(10,5))
    plt.scatter(df['Math'], df['English'], color='green', alpha=0.5)
    plt.title('Math vs English Marks')  
    plt.xlabel('Math Marks')
    plt.ylabel('English Marks')
    st.pyplot(plt)

    

