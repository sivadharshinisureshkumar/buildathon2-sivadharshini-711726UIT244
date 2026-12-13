"""
My Buildathon 2 project (Streamlit)
TODO: change this line to your project name

Run (terminal inside the project-streamlit folder):
    streamlit run app.py

This boilerplate already works: you type something, click Add, and it shows a list.
Keep the 7-part structure, and replace the example parts with YOUR idea.
"""

import streamlit as st

st.title("Student Marks Management System")

st.header("Enter Student Details")

name = st.text_input("Student Name")
reg_no = st.text_input("Register Number")

st.subheader("Enter Marks")

m1 = st.number_input("Tamil", 0, 100)
m2 = st.number_input("English", 0, 100)
m3 = st.number_input("Python", 0, 100)

if st.button("Calculate Result"):

    total = m1 + m2 + m3
    percentage = total / 3

    if percentage >= 90:
        grade = "A"
    elif percentage >= 75:
        grade = "B"
    elif percentage >= 50:
        grade = "C"
    else:
        grade = "Fail"

    st.success("Result Generated!")

    st.write("Student Name:", name)
    st.write("Register Number:", reg_no)
    st.write("Total Marks:", total)
    st.write("Percentage:", percentage)
    st.write("Grade:", grade)
