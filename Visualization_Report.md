# Data Visualization Report
## Student Performance Data Visualization — CodeAlpha Task 3

### Objective
Present student performance information through charts and an interactive dashboard so that score distributions, subject differences, and possible relationships are easy to explore.

### Dataset
- Records: 1,000
- Fields: 12
- Dataset: `data/student_performance.csv`
- The dataset is generated sample data for demonstration, not real student information.

### Main visual insights
- Average Math score: **59.53**
- Average Reading score: **62.64**
- Average Writing score: **59.98**
- Highest average subject score: **Reading**
- Average score for students marked Completed in test preparation: **63.22**
- Average score for students marked Not Completed: **58.36**
- Correlation between study hours and Math score: **0.47**
- Correlation between attendance and average subject scores (Reading): **0.17**

### Visuals produced
1. Average score distribution
2. Average score by subject
3. Study hours vs average score with trend line
4. Score distribution by test preparation
5. Attendance vs average score with trend line
6. Correlation heatmap
7. Performance-level distribution

### How to explore
Run `streamlit run app.py` and use the sidebar filters to compare gender and test-preparation groups. The dashboard also supports viewing and downloading the filtered records.

### Conclusion
The charts provide a visual summary of student scores and study-related variables. They help communicate patterns that can be investigated further through EDA and statistical testing. Since the dataset is synthetic, the findings are for demonstration only and should not be generalized to real students.
