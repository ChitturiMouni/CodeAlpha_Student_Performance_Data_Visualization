import streamlit as st
import pandas as pd
import plotly.express as px
from pathlib import Path

st.set_page_config(page_title="Student Performance Visual Analytics", page_icon="📊", layout="wide")
st.title("📊 Student Performance – Visual Analytics")
st.caption("CodeAlpha Data Analytics Internship | Task 3: Data Visualization")
st.info("This dashboard uses generated sample student data for learning and demonstration. It does not represent real students or an institution.")

@st.cache_data
def load_data():
    d = pd.read_csv(Path("data") / "student_performance.csv")
    for c in ["Math_Score","Reading_Score","Writing_Score","Study_Hours_Per_Day","Attendance_Percent"]:
        d[c] = pd.to_numeric(d[c], errors="coerce")
    d["Average_Score"] = d[["Math_Score","Reading_Score","Writing_Score"]].mean(axis=1)
    return d

df = load_data()
st.sidebar.header("Dashboard filters")
genders = st.sidebar.multiselect("Gender", sorted(df["Gender"].dropna().unique()), default=sorted(df["Gender"].dropna().unique()))
preps = st.sidebar.multiselect("Test preparation", sorted(df["Test_Preparation"].dropna().unique()), default=sorted(df["Test_Preparation"].dropna().unique()))
filtered = df[df["Gender"].isin(genders) & df["Test_Preparation"].isin(preps)].copy()

if filtered.empty:
    st.warning("No records match the selected filters.")
    st.stop()

c1,c2,c3,c4 = st.columns(4)
c1.metric("Students", f"{filtered['Student_ID'].nunique():,}")
c2.metric("Average score", f"{filtered['Average_Score'].mean():.1f}/100")
c3.metric("Average study time", f"{filtered['Study_Hours_Per_Day'].mean():.1f} hrs/day")
c4.metric("Average attendance", f"{filtered['Attendance_Percent'].mean():.1f}%")

st.subheader("Academic performance")
left,right = st.columns(2)
with left:
    subject = filtered[["Math_Score","Reading_Score","Writing_Score"]].mean().rename_axis("Subject").reset_index(name="Average Score")
    subject["Subject"] = subject["Subject"].str.replace("_Score","",regex=False)
    st.plotly_chart(px.bar(subject, x="Subject", y="Average Score", color="Subject", text_auto=".1f", title="Average Score by Subject"), use_container_width=True)
with right:
    st.plotly_chart(px.histogram(filtered, x="Average_Score", nbins=20, marginal="box", title="Distribution of Average Scores"), use_container_width=True)

st.subheader("Study habits and performance")
left,right = st.columns(2)
with left:
    st.plotly_chart(px.scatter(filtered, x="Study_Hours_Per_Day", y="Average_Score", color="Test_Preparation", trendline="ols", opacity=.7, title="Study Hours vs Average Score"), use_container_width=True)
with right:
    st.plotly_chart(px.scatter(filtered, x="Attendance_Percent", y="Average_Score", color="Gender", trendline="ols", opacity=.7, title="Attendance vs Average Score"), use_container_width=True)

st.subheader("Test preparation impact")
st.plotly_chart(px.box(filtered, x="Test_Preparation", y="Average_Score", color="Test_Preparation", title="Average Score Distribution by Test Preparation"), use_container_width=True)

st.subheader("Correlation overview")
corr = filtered[["Math_Score","Reading_Score","Writing_Score","Study_Hours_Per_Day","Attendance_Percent"]].corr()
st.plotly_chart(px.imshow(corr, text_auto=".2f", zmin=-1, zmax=1, color_continuous_scale="RdBu", title="Correlation Heatmap"), use_container_width=True)

st.subheader("Data preview")
st.dataframe(filtered, use_container_width=True, hide_index=True)
st.download_button("Download filtered data (CSV)", filtered.to_csv(index=False).encode("utf-8"), "student_performance_filtered.csv", "text/csv")
