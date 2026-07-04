import streamlit as st
import pandas as pd
import plotly.express as px

st.set_page_config(
    page_title="Placement Skill Gap Dashboard",
    layout="wide",
    page_icon="🎯"
)

df = pd.read_csv("data/placement_data.csv")

st.title("🎯 Placement Skill Gap Analytics Dashboard")

st.write(
    "Analyze students' placement readiness, identify skill gaps, and discover improvement opportunities."
)

st.sidebar.header("Filters")

department = st.sidebar.multiselect(
    "Department",
    options=df["Department"].unique(),
    default=df["Department"].unique()
)

filtered_df = df[df["Department"].isin(department)]

col1, col2, col3 = st.columns(3)

col1.metric(
    "Students",
    len(filtered_df)
)

col2.metric(
    "Placement Ready",
    filtered_df["Placement Ready"].value_counts().get("Yes", 0)
)

col3.metric(
    "Need Improvement",
    filtered_df["Placement Ready"].value_counts().get("No", 0)
)

st.divider()

skill_cols = [
    "Python",
    "Java",
    "SQL",
    "Communication",
    "Aptitude"
]

avg_scores = filtered_df[skill_cols].mean().reset_index()

avg_scores.columns = ["Skill", "Average Score"]

fig = px.bar(
    avg_scores,
    x="Skill",
    y="Average Score",
    color="Average Score",
    text="Average Score",
    title="Average Skill Scores"
)

st.plotly_chart(fig, use_container_width=True)

st.divider()

st.subheader("Placement Readiness")

pie = px.pie(
    filtered_df,
    names="Placement Ready",
    title="Placement Status"
)

st.plotly_chart(pie, use_container_width=True)

st.divider()

st.subheader("Skill Gap Analysis")

threshold = 75

gaps = []

for skill in skill_cols:
    gaps.append({
        "Skill": skill,
        "Students Below Threshold":
            (filtered_df[skill] < threshold).sum()
    })

gap_df = pd.DataFrame(gaps)

gap_chart = px.bar(
    gap_df,
    x="Skill",
    y="Students Below Threshold",
    color="Students Below Threshold",
    text="Students Below Threshold",
    title="Students Requiring Improvement"
)

st.plotly_chart(gap_chart, use_container_width=True)

st.divider()

st.subheader("Student Records")

st.dataframe(filtered_df, use_container_width=True)

st.divider()

st.subheader("Recommendation Engine")

recommendations = []

for _, row in filtered_df.iterrows():

    weak = []

    for skill in skill_cols:
        if row[skill] < threshold:
            weak.append(skill)

    if weak:
        recommendations.append({
            "Student": row["Student"],
            "Recommendation":
                "Improve " + ", ".join(weak)
        })

if recommendations:

    rec_df = pd.DataFrame(recommendations)
    st.dataframe(rec_df, use_container_width=True)

else:

    st.success("All selected students meet the expected skill threshold.") 