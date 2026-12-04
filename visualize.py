from pathlib import Path
import pandas as pd
import plotly.express as px

ROOT = Path(__file__).resolve().parent
DATA = ROOT / "data" / "student_performance.csv"
OUT = ROOT / "outputs"
OUT.mkdir(exist_ok=True)

df = pd.read_csv(DATA)
score_cols = ["Math_Score", "Reading_Score", "Writing_Score"]
for col in ["Study_Hours_Per_Day", "Attendance_Percent"] + score_cols:
    df[col] = pd.to_numeric(df[col], errors="coerce")
df["Average_Score"] = df[score_cols].mean(axis=1)
df["Test_Preparation"] = df["Test_Preparation"].fillna("Unknown")
df["Gender"] = df["Gender"].fillna("Unknown")

# 1. Average score distribution
fig = px.histogram(
    df, x="Average_Score", nbins=20, marginal="box",
    title="Distribution of Student Average Scores",
    labels={"Average_Score": "Average Score", "count": "Number of Students"}
)
fig.write_html(OUT / "01_score_distribution.html", include_plotlyjs="cdn")

# 2. Subject performance comparison
subject_means = df[score_cols].mean().rename_axis("Subject").reset_index(name="Average Score")
subject_means["Subject"] = subject_means["Subject"].str.replace("_Score", "", regex=False)
fig = px.bar(
    subject_means, x="Subject", y="Average Score", color="Subject",
    title="Average Performance by Subject", text_auto=".1f"
)
fig.write_html(OUT / "02_subject_comparison.html", include_plotlyjs="cdn")
subject_means.to_csv(OUT / "subject_average_scores.csv", index=False)

# 3. Study time vs average score
fig = px.scatter(
    df, x="Study_Hours_Per_Day", y="Average_Score", color="Test_Preparation",
    trendline="ols", opacity=0.7,
    title="Study Hours vs Average Score",
    labels={"Study_Hours_Per_Day": "Study Hours per Day", "Average_Score": "Average Score"}
)
fig.write_html(OUT / "03_study_hours_vs_score.html", include_plotlyjs="cdn")

# 4. Test preparation comparison
prep_summary = df.groupby("Test_Preparation", dropna=False)["Average_Score"].agg(["count","mean","median"]).reset_index()
fig = px.box(
    df, x="Test_Preparation", y="Average_Score", color="Test_Preparation",
    title="Score Distribution by Test Preparation",
    labels={"Test_Preparation": "Test Preparation", "Average_Score": "Average Score"}
)
fig.write_html(OUT / "04_test_preparation_comparison.html", include_plotlyjs="cdn")
prep_summary.to_csv(OUT / "test_preparation_summary.csv", index=False)

# 5. Attendance and score relationship
fig = px.scatter(
    df, x="Attendance_Percent", y="Average_Score", color="Gender",
    trendline="ols", opacity=0.7,
    title="Attendance vs Average Score",
    labels={"Attendance_Percent": "Attendance (%)", "Average_Score": "Average Score"}
)
fig.write_html(OUT / "05_attendance_vs_score.html", include_plotlyjs="cdn")

# 6. Correlation heatmap
corr = df[score_cols + ["Study_Hours_Per_Day", "Attendance_Percent"]].corr()
fig = px.imshow(
    corr, text_auto=".2f", zmin=-1, zmax=1, color_continuous_scale="RdBu",
    title="Correlation Between Study Habits and Subject Scores"
)
fig.write_html(OUT / "06_correlation_heatmap.html", include_plotlyjs="cdn")
corr.to_csv(OUT / "correlation_matrix.csv")

# 7. Performance-level distribution
if "Performance_Level" in df.columns:
    levels = df["Performance_Level"].value_counts(dropna=False).rename_axis("Performance Level").reset_index(name="Students")
    fig = px.pie(levels, names="Performance Level", values="Students", hole=0.4,
                 title="Student Distribution by Performance Level")
    fig.write_html(OUT / "07_performance_level_distribution.html", include_plotlyjs="cdn")
    levels.to_csv(OUT / "performance_level_counts.csv", index=False)

# Key metrics summary
metrics = {
    "students": int(df["Student_ID"].nunique()),
    "average_score": round(float(df["Average_Score"].mean()), 2),
    "math_average": round(float(df["Math_Score"].mean()), 2),
    "reading_average": round(float(df["Reading_Score"].mean()), 2),
    "writing_average": round(float(df["Writing_Score"].mean()), 2),
    "study_hours_average": round(float(df["Study_Hours_Per_Day"].mean()), 2),
    "attendance_average": round(float(df["Attendance_Percent"].mean()), 2),
}
pd.DataFrame([metrics]).to_csv(OUT / "dashboard_metrics.csv", index=False)
print("Visualization outputs created successfully.")
print("Key metrics:", metrics)
print("Charts saved in:", OUT)
