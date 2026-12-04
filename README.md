# Student Performance Data Visualization

## CodeAlpha Internship — Task 3: Data Visualization

### Project objective
Turn student performance data into clear charts and an interactive dashboard to make patterns easier to understand.

### Dataset
The project uses the same 1,000-row generated sample dataset as the EDA project:
`data/student_performance.csv`

The dataset is synthetic sample data for learning. It does not contain real student records and should not be described as real institutional data.

### Visualizations included
1. Distribution of student average scores
2. Average performance by subject
3. Study hours vs average score, with trend line
4. Score distribution by test-preparation status
5. Attendance vs average score, with trend line
6. Correlation heatmap
7. Performance-level distribution

### Interactive dashboard
The Streamlit dashboard includes filters for gender and test-preparation status, KPI metrics, interactive Plotly charts, a data preview, and CSV download.

### Setup
```bash
pip install -r requirements.txt
```

### Generate visualization files
```bash
python visualize.py
```
Interactive HTML charts and summary CSV files are saved in `outputs/`.

### Run the dashboard
```bash
streamlit run app.py
```

### GitHub repository name
`CodeAlpha_Student_Performance_Data_Visualization`

### Suggested project description
Created an interactive Student Performance Data Visualization project using Python, Pandas, Plotly and Streamlit. Visualized subject scores, study habits, attendance and test-preparation patterns through interactive charts and a dashboard.
