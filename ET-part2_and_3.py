import sqlite3
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import streamlit as st
st.set_page_config(page_title="Student Performance App", layout="wide")
CSV_FILE = "final_preprocessed_dataset.csv"
DB_FILE = "student_performance.db"
COLUMNS = [
    "Hours_Studied", "Attendance", "Parental_Involvement", "Access_to_Resources",
    "Extracurricular_Activities", "Sleep_Hours", "Previous_Scores", "Motivation_Level",
    "Internet_Access", "Tutoring_Sessions", "Family_Income", "Teacher_Quality",
    "School_Type", "Peer_Influence", "Physical_Activity", "Learning_Disabilities",
    "Parental_Education_Level", "Distance_from_Home", "Gender", "Exam_Score",
    "Study_Efficiency", "Performance_Category"
]
def get_connection():
    return sqlite3.connect(DB_FILE)
def init_db():
    conn = get_connection()
    cur = conn.cursor()
    cur.execute("""
        CREATE TABLE IF NOT EXISTS student (
            student_id INTEGER PRIMARY KEY AUTOINCREMENT,
            Hours_Studied INTEGER,
            Attendance INTEGER,
            Parental_Involvement TEXT,
            Access_to_Resources TEXT,
            Extracurricular_Activities TEXT,
            Sleep_Hours INTEGER,
            Previous_Scores INTEGER,
            Motivation_Level TEXT,
            Internet_Access TEXT,
            Tutoring_Sessions INTEGER,
            Family_Income TEXT,
            Teacher_Quality TEXT,
            School_Type TEXT,
            Peer_Influence TEXT,
            Physical_Activity INTEGER,
            Learning_Disabilities TEXT,
            Parental_Education_Level TEXT,
            Distance_from_Home TEXT,
            Gender TEXT,
            Exam_Score INTEGER,
            Study_Efficiency REAL,
            Performance_Category TEXT
        )
    """)
    conn.commit()
    cur.execute("SELECT COUNT(*) FROM student")
    count = cur.fetchone()[0]
    if count == 0:
        df_csv = pd.read_csv(CSV_FILE)
        df_csv = df_csv[COLUMNS]
        df_csv.to_sql("student", conn, if_exists="append", index=False)
    conn.close()
init_db()


def clamp_value(val, min_val=0, max_val=None, as_float=False):
    if pd.isna(val):
        return float(min_val) if as_float else int(min_val)
    num = float(val) if as_float else int(val)
    if num < min_val:
        num = float(min_val) if as_float else int(min_val)
    if max_val is not None and num > max_val:
        num = float(max_val) if as_float else int(max_val)
    return num


def get_option_index(options, val):
    return options.index(val) if val in options else 0


def validate_student_inputs(values):
    rules = [
        ("Hours_Studied", 0, None),
        ("Attendance", 0, 100),
        ("Sleep_Hours", 0, 24),
        ("Previous_Scores", 0, 100),
        ("Tutoring_Sessions", 0, None),
        ("Physical_Activity", 0, None),
        ("Exam_Score", 0, 100),
        ("Study_Efficiency", 0.0, None),
    ]
    errors = []
    for name, min_val, max_val in rules:
        val = values.get(name)
        if val is None:
            errors.append(f"{name} cannot be empty.")
        elif val < min_val:
            errors.append(f"{name} cannot be negative (minimum is {min_val}).")
        elif max_val is not None and val > max_val:
            errors.append(f"{name} cannot exceed {max_val}.")
    return errors


def render_student_inputs(row=None):
    c1, c2, c3 = st.columns(3)
    hours_studied = c1.number_input(
        "Hours_Studied", step=1,
        value=clamp_value(row["Hours_Studied"], 0) if row is not None else 20
    )
    attendance = c2.number_input(
        "Attendance", step=1,
        value=clamp_value(row["Attendance"], 0, 100) if row is not None else 80
    )
    parental_involvement = c3.selectbox(
        "Parental_Involvement", ["Low", "Medium", "High"],
        index=get_option_index(["Low", "Medium", "High"], row["Parental_Involvement"]) if row is not None else 0
    )
    access_to_resources = c1.selectbox(
        "Access_to_Resources", ["Low", "Medium", "High"],
        index=get_option_index(["Low", "Medium", "High"], row["Access_to_Resources"]) if row is not None else 0
    )
    extracurricular = c2.selectbox(
        "Extracurricular_Activities", ["Yes", "No"],
        index=get_option_index(["Yes", "No"], row["Extracurricular_Activities"]) if row is not None else 0
    )
    sleep_hours = c3.number_input(
        "Sleep_Hours", step=1,
        value=clamp_value(row["Sleep_Hours"], 0, 24) if row is not None else 7
    )
    previous_scores = c1.number_input(
        "Previous_Scores", step=1,
        value=clamp_value(row["Previous_Scores"], 0, 100) if row is not None else 70
    )
    motivation_level = c2.selectbox(
        "Motivation_Level", ["Low", "Medium", "High"],
        index=get_option_index(["Low", "Medium", "High"], row["Motivation_Level"]) if row is not None else 0
    )
    internet_access = c3.selectbox(
        "Internet_Access", ["Yes", "No"],
        index=get_option_index(["Yes", "No"], row["Internet_Access"]) if row is not None else 0
    )
    tutoring_sessions = c1.number_input(
        "Tutoring_Sessions", step=1,
        value=clamp_value(row["Tutoring_Sessions"], 0) if row is not None else 1
    )
    family_income = c2.selectbox(
        "Family_Income", ["Low", "Medium", "High"],
        index=get_option_index(["Low", "Medium", "High"], row["Family_Income"]) if row is not None else 0
    )
    teacher_quality = c3.selectbox(
        "Teacher_Quality", ["Low", "Medium", "High"],
        index=get_option_index(["Low", "Medium", "High"], row["Teacher_Quality"]) if row is not None else 0
    )
    school_type = c1.selectbox(
        "School_Type", ["Public", "Private"],
        index=get_option_index(["Public", "Private"], row["School_Type"]) if row is not None else 0
    )
    peer_influence = c2.selectbox(
        "Peer_Influence", ["Positive", "Neutral", "Negative"],
        index=get_option_index(["Positive", "Neutral", "Negative"], row["Peer_Influence"]) if row is not None else 0
    )
    physical_activity = c3.number_input(
        "Physical_Activity", step=1,
        value=clamp_value(row["Physical_Activity"], 0) if row is not None else 3
    )
    learning_disabilities = c1.selectbox(
        "Learning_Disabilities", ["No", "Yes"],
        index=get_option_index(["No", "Yes"], row["Learning_Disabilities"]) if row is not None else 0
    )
    parental_education = c2.selectbox(
        "Parental_Education_Level", ["High School", "College", "Postgraduate"],
        index=get_option_index(["High School", "College", "Postgraduate"], row["Parental_Education_Level"]) if row is not None else 0
    )
    distance_from_home = c3.selectbox(
        "Distance_from_Home", ["Near", "Moderate", "Far"],
        index=get_option_index(["Near", "Moderate", "Far"], row["Distance_from_Home"]) if row is not None else 0
    )
    gender = c1.selectbox(
        "Gender", ["Male", "Female"],
        index=get_option_index(["Male", "Female"], row["Gender"]) if row is not None else 0
    )
    exam_score = c2.number_input(
        "Exam_Score", step=1,
        value=clamp_value(row["Exam_Score"], 0, 100) if row is not None else 70
    )
    study_efficiency = c3.number_input(
        "Study_Efficiency",
        value=clamp_value(row["Study_Efficiency"], 0.0, as_float=True) if row is not None else 3.0
    )
    performance_category = c1.selectbox(
        "Performance_Category", ["Good", "Excellent", "Need Improvement"],
        index=get_option_index(["Good", "Excellent", "Need Improvement"], row["Performance_Category"]) if row is not None else 0
    )
    numeric_values = {
        "Hours_Studied": hours_studied,
        "Attendance": attendance,
        "Sleep_Hours": sleep_hours,
        "Previous_Scores": previous_scores,
        "Tutoring_Sessions": tutoring_sessions,
        "Physical_Activity": physical_activity,
        "Exam_Score": exam_score,
        "Study_Efficiency": study_efficiency,
    }
    row_tuple = (
        hours_studied, attendance, parental_involvement, access_to_resources,
        extracurricular, sleep_hours, previous_scores, motivation_level,
        internet_access, tutoring_sessions, family_income, teacher_quality,
        school_type, peer_influence, physical_activity, learning_disabilities,
        parental_education, distance_from_home, gender, exam_score,
        study_efficiency, performance_category
    )
    return numeric_values, row_tuple


page = st.sidebar.radio("Navigation", ["Dashboard", "Database CRUD"])
if page == "Dashboard":
    st.title("Student Performance Dashboard")
    df = pd.read_csv(CSV_FILE)
    if "Unnamed: 0" in df.columns:
        df = df.drop(columns=["Unnamed: 0"])
    st.sidebar.header("Filters")
    gender_filter = st.sidebar.selectbox("Gender", ["All"] + sorted(df["Gender"].unique().tolist()))
    parental_filter = st.sidebar.selectbox("Parental Involvement", ["All"] + sorted(df["Parental_Involvement"].unique().tolist()))
    resource_filter = st.sidebar.selectbox("Access to Resources", ["All"] + sorted(df["Access_to_Resources"].unique().tolist()))
    motivation_filter = st.sidebar.selectbox("Motivation Level", ["All"] + sorted(df["Motivation_Level"].unique().tolist()))
    filtered_df = df.copy()
    if gender_filter != "All":
        filtered_df = filtered_df[filtered_df["Gender"] == gender_filter]
    if parental_filter != "All":
        filtered_df = filtered_df[filtered_df["Parental_Involvement"] == parental_filter]
    if resource_filter != "All":
        filtered_df = filtered_df[filtered_df["Access_to_Resources"] == resource_filter]
    if motivation_filter != "All":
        filtered_df = filtered_df[filtered_df["Motivation_Level"] == motivation_filter]
    st.subheader("Overall Student Statistics")
    col1, col2, col3 = st.columns(3)
    if len(filtered_df) > 0:
        col1.metric("Average Exam Score", round(np.mean(filtered_df["Exam_Score"]), 2))
        col2.metric("Average Attendance", round(np.mean(filtered_df["Attendance"]), 2))
        col3.metric("Average Study Hours", round(np.mean(filtered_df["Hours_Studied"]), 2))
    else:
        col1.metric("Average Exam Score", 0)
        col2.metric("Average Attendance", 0)
        col3.metric("Average Study Hours", 0)
    st.subheader("Filtered Student Records")
    st.dataframe(filtered_df)
    csv_data = filtered_df.to_csv(index=False).encode("utf-8")
    st.download_button("Download Filtered Records as CSV", data=csv_data, file_name="filtered_students.csv", mime="text/csv")
    st.subheader("Average Exam Score by Parental Involvement")
    summary_table = filtered_df.groupby("Parental_Involvement")["Exam_Score"].mean().reset_index()
    summary_table.columns = ["Parental_Involvement", "Average_Exam_Score"]
    st.table(summary_table)
    st.subheader("Visualizations")
    if len(filtered_df) > 0:
        c1, c2 = st.columns(2)
        with c1:
            fig1, ax1 = plt.subplots()
            gender_avg = filtered_df.groupby("Gender")["Exam_Score"].mean()
            ax1.bar(gender_avg.index, gender_avg.values, color=["skyblue", "lightcoral"])
            ax1.set_title("Average Exam Score by Gender")
            ax1.set_xlabel("Gender")
            ax1.set_ylabel("Average Exam Score")
            st.pyplot(fig1)
            plt.close(fig1)
        with c2:
            fig2, ax2 = plt.subplots()
            perf_counts = filtered_df["Performance_Category"].value_counts()
            ax2.pie(perf_counts.values, labels=perf_counts.index, autopct="%1.1f%%")
            ax2.set_title("Distribution Across Performance Categories")
            st.pyplot(fig2)
            plt.close(fig2)
        c3, c4 = st.columns(2)
        with c3:
            fig3, ax3 = plt.subplots()
            ax3.hist(filtered_df["Exam_Score"], bins=20, color="lightgreen", edgecolor="black")
            ax3.set_title("Distribution of Exam Scores")
            ax3.set_xlabel("Exam Score")
            ax3.set_ylabel("Number of Students")
            st.pyplot(fig3)
            plt.close(fig3)
        with c4:
            fig4, ax4 = plt.subplots()
            ax4.scatter(filtered_df["Hours_Studied"], filtered_df["Exam_Score"], alpha=0.5)
            ax4.set_title("Hours Studied vs Exam Score")
            ax4.set_xlabel("Hours Studied")
            ax4.set_ylabel("Exam Score")
            st.pyplot(fig4)
            plt.close(fig4)
    else:
        st.warning("No records match the selected filters.")
elif page == "Database CRUD":
    st.title("Student Database Management (SQLite)")
    operation = st.selectbox("Select Operation", ["Read", "Create", "Update", "Delete"])
    conn = get_connection()
    if operation == "Read":
        st.subheader("All Student Records")
        search_id = st.number_input("Search by Student ID (0 for all)", step=1, value=0)
        if search_id < 0:
            st.error("Student ID cannot be negative.")
        else:
            if search_id > 0:
                df_db = pd.read_sql_query("SELECT * FROM student WHERE student_id = ?", conn, params=(search_id,))
            else:
                df_db = pd.read_sql_query("SELECT * FROM student", conn)
            st.write("Total Records:", len(df_db))
            st.dataframe(df_db)
    elif operation == "Create":
        st.subheader("Add New Student")
        with st.form("create_form"):
            numeric_values, row_tuple = render_student_inputs()
            submitted = st.form_submit_button("Add Student")
            if submitted:
                errors = validate_student_inputs(numeric_values)
                if errors:
                    for err in errors:
                        st.error(err)
                else:
                    cur = conn.cursor()
                    cur.execute("""
                        INSERT INTO student (
                            Hours_Studied, Attendance, Parental_Involvement, Access_to_Resources,
                            Extracurricular_Activities, Sleep_Hours, Previous_Scores, Motivation_Level,
                            Internet_Access, Tutoring_Sessions, Family_Income, Teacher_Quality,
                            School_Type, Peer_Influence, Physical_Activity, Learning_Disabilities,
                            Parental_Education_Level, Distance_from_Home, Gender, Exam_Score,
                            Study_Efficiency, Performance_Category
                        ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
                    """, row_tuple)
                    conn.commit()
                    st.success(f"Student added with student_id: {cur.lastrowid}")
    elif operation == "Update":
        st.subheader("Update Student Record")
        student_id = st.number_input("Enter Student ID to Update", step=1, value=1)
        if student_id < 1:
            st.error("Student ID must be at least 1.")
        else:
            row_df = pd.read_sql_query("SELECT * FROM student WHERE student_id = ?", conn, params=(student_id,))
            if len(row_df) > 0:
                row = row_df.iloc[0]
                with st.form("update_form"):
                    numeric_values, row_tuple = render_student_inputs(row)
                    updated = st.form_submit_button("Update Student")
                    if updated:
                        errors = validate_student_inputs(numeric_values)
                        if errors:
                            for err in errors:
                                st.error(err)
                        else:
                            cur = conn.cursor()
                            cur.execute("""
                                UPDATE student SET
                                    Hours_Studied=?, Attendance=?, Parental_Involvement=?, Access_to_Resources=?,
                                    Extracurricular_Activities=?, Sleep_Hours=?, Previous_Scores=?, Motivation_Level=?,
                                    Internet_Access=?, Tutoring_Sessions=?, Family_Income=?, Teacher_Quality=?,
                                    School_Type=?, Peer_Influence=?, Physical_Activity=?, Learning_Disabilities=?,
                                    Parental_Education_Level=?, Distance_from_Home=?, Gender=?, Exam_Score=?,
                                    Study_Efficiency=?, Performance_Category=?
                                WHERE student_id=?
                            """, row_tuple + (student_id,))
                            conn.commit()
                            st.success(f"Student {student_id} updated successfully.")
            else:
                st.warning("Student ID not found.")
    elif operation == "Delete":
        st.subheader("Delete Student Record")
        student_id = st.number_input("Enter Student ID to Delete", step=1, value=1)
        if st.button("Delete Student"):
            if student_id < 1:
                st.error("Student ID must be at least 1.")
            else:
                cur = conn.cursor()
                cur.execute("DELETE FROM student WHERE student_id = ?", (student_id,))
                conn.commit()
                if cur.rowcount > 0:
                    st.success(f"Student {student_id} deleted successfully.")
                else:
                    st.warning("Student ID not found.")
    conn.close()
