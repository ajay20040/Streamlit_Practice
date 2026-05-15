# app.py

import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

# Title
st.title("Student Data Analysis")

# Load CSV File
df = pd.read_csv("student_data_modified (1).csv")
st.write(df)
# BAR CHART

st.subheader("Bar Chart - Average Marks by Subject")

# average marks
avg_marks = df.groupby("Subject")["Marks"].mean()

# Create bar chart
fig1, ax1 = plt.subplots()
ax1.bar(avg_marks.index, avg_marks.values)

# Labels
ax1.set_xlabel("Subjects")
ax1.set_ylabel("Average Marks")
ax1.set_title("Average Marks by Subject")

# Display 
st.pyplot(fig1)


# PIE CHART


st.subheader("Pie Chart - Students in Each City")

# Count 
city_count = df["City"].value_counts()

#  pie chart
fig2, ax2 = plt.subplots()

ax2.pie(
    city_count.values,
    labels=city_count.index,
    autopct='%1.1f%%'
)

ax2.set_title("Students by City")

# Display chart
st.pyplot(fig2)