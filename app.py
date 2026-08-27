import streamlit as st
import pandas as pd
import plotly.express as px


# -----------------------------
# Page Setup
# -----------------------------

st.set_page_config(
    page_title="Employee Analytics Dashboard",
    page_icon="📊",
    layout="wide"
)

st.title("📊 Employee Analytics Dashboard")

st.write(
    "Interactive analysis of employee compensation, performance, "
    "experience, satisfaction, and workforce distribution."
)


# -----------------------------
# Load Data
# -----------------------------

df = pd.read_csv("data/employees.csv")


# -----------------------------
# Sidebar Filters
# -----------------------------

st.sidebar.header("🔎 Filters")

department = st.sidebar.selectbox(
    "Department",
    ["All"] + sorted(df["Department"].unique().tolist())
)

job_role = st.sidebar.selectbox(
    "Job Role",
    ["All"] + sorted(df["Job_Role"].unique().tolist())
)

gender = st.sidebar.selectbox(
    "Gender",
    ["All"] + sorted(df["Gender"].unique().tolist())
)


# -----------------------------
# Apply Filters
# -----------------------------

filtered_df = df.copy()

if department != "All":
    filtered_df = filtered_df[
        filtered_df["Department"] == department
    ]

if job_role != "All":
    filtered_df = filtered_df[
        filtered_df["Job_Role"] == job_role
    ]

if gender != "All":
    filtered_df = filtered_df[
        filtered_df["Gender"] == gender
    ]


# -----------------------------
# Check for Empty Data
# -----------------------------

if filtered_df.empty:

    st.warning("No employees match the selected filters.")

else:

    # -----------------------------
    # KPI Section
    # -----------------------------

    st.subheader("Key Metrics")

    col1, col2, col3, col4 = st.columns(4)

    with col1:
        st.metric(
            "Total Employees",
            filtered_df["Employee_ID"].nunique()
        )

    with col2:
        st.metric(
            "Average Salary",
            f'${filtered_df["Salary"].mean():,.0f}'
        )

    with col3:
        st.metric(
            "Average Bonus",
            f'${filtered_df["Bonus"].mean():,.0f}'
        )

    with col4:
        st.metric(
            "Average Satisfaction",
            f'{filtered_df["Satisfaction_Score"].mean():.2f}'
        )


    # -----------------------------
    # Employee Count by Department
    # -----------------------------

    department_count = (
        filtered_df["Department"]
        .value_counts()
        .reset_index()
    )

    department_count.columns = [
        "Department",
        "Employee_Count"
    ]

    fig1 = px.bar(
        department_count,
        x="Department",
        y="Employee_Count",
        color="Department",
        title="Employee Count by Department",
        color_discrete_sequence=px.colors.qualitative.Set2
    )

    fig1.update_layout(
        showlegend=False
    )


    # -----------------------------
    # Average Salary by Department
    # -----------------------------

    department_salary = (
        filtered_df.groupby("Department")["Salary"]
        .mean()
        .sort_values(ascending=False)
        .reset_index()
    )

    fig2 = px.bar(
        department_salary,
        x="Department",
        y="Salary",
        color="Department",
        title="Average Salary by Department",
        color_discrete_sequence=px.colors.qualitative.Set2
    )

    fig2.update_layout(
        showlegend=False,
        yaxis_title="Average Salary ($)"
    )


    # -----------------------------
    # First Row of Charts
    # -----------------------------

    col1, col2 = st.columns(2)

    with col1:
        st.plotly_chart(
            fig1,
            use_container_width=True
        )

    with col2:
        st.plotly_chart(
            fig2,
            use_container_width=True
        )


    # -----------------------------
    # Average Salary by Job Role
    # -----------------------------

    role_salary = (
        filtered_df.groupby("Job_Role")["Salary"]
        .mean()
        .sort_values(ascending=True)
        .reset_index()
    )

    fig3 = px.bar(
        role_salary,
        x="Salary",
        y="Job_Role",
        orientation="h",
        color="Salary",
        title="Average Salary by Job Role",
        color_continuous_scale="Viridis"
    )

    fig3.update_layout(
        xaxis_title="Average Salary ($)",
        yaxis_title="Job Role"
    )


    # -----------------------------
    # Average Salary by Experience
    # -----------------------------

    experience_salary = (
        filtered_df.groupby("Experience")["Salary"]
        .mean()
        .sort_index()
        .reset_index()
    )

    fig4 = px.line(
        experience_salary,
        x="Experience",
        y="Salary",
        markers=True,
        title="Average Salary by Experience"
    )

    fig4.update_layout(
        xaxis_title="Experience",
        yaxis_title="Average Salary ($)"
    )


    # -----------------------------
    # Second Row of Charts
    # -----------------------------

    col1, col2 = st.columns(2)

    with col1:
        st.plotly_chart(
            fig3,
            use_container_width=True
        )

    with col2:
        st.plotly_chart(
            fig4,
            use_container_width=True
        )


    # -----------------------------
    # Salary vs Bonus
    # -----------------------------

    fig5 = px.scatter(
        filtered_df,
        x="Salary",
        y="Bonus",
        color="Department",
        hover_data=[
            "Employee_ID",
            "Job_Role",
            "Department"
        ],
        title="Salary vs Bonus"
    )

    fig5.update_layout(
        xaxis_title="Salary ($)",
        yaxis_title="Bonus ($)"
    )


    # -----------------------------
    # Performance Rating vs Salary
    # -----------------------------

    fig6 = px.scatter(
        filtered_df,
        x="Performance_Rating",
        y="Salary",
        color="Department",
        hover_data=[
            "Employee_ID",
            "Job_Role",
            "Department"
        ],
        title="Performance Rating vs Salary"
    )

    fig6.update_layout(
        xaxis_title="Performance Rating",
        yaxis_title="Salary ($)"
    )


    # -----------------------------
    # Third Row of Charts
    # -----------------------------

    col1, col2 = st.columns(2)

    with col1:
        st.plotly_chart(
            fig5,
            use_container_width=True
        )

    with col2:
        st.plotly_chart(
            fig6,
            use_container_width=True
        )


    # -----------------------------
    # Salary Distribution
    # -----------------------------

    fig7 = px.box(
        filtered_df,
        x="Department",
        y="Salary",
        color="Department",
        title="Salary Distribution by Department",
        color_discrete_sequence=px.colors.qualitative.Set2
    )

    fig7.update_layout(
        showlegend=False,
        xaxis_title="Department",
        yaxis_title="Salary ($)"
    )

    st.plotly_chart(
        fig7,
        use_container_width=True
    )


    # -----------------------------
    # Employee Data
    # -----------------------------

    st.subheader("Employee Data")

    st.write(
        f"Showing {len(filtered_df)} employees based on the selected filters."
    )

    st.dataframe(
        filtered_df,
        use_container_width=True
    )


    # -----------------------------
    # Download Filtered Data
    # -----------------------------

    csv = filtered_df.to_csv(index=False)

    st.download_button(
        label="⬇️ Download Filtered Data",
        data=csv,
        file_name="filtered_employees.csv",
        mime="text/csv"
    )