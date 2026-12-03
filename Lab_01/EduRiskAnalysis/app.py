import streamlit as st
import pandas as pd

st.set_page_config(
    page_title="EduRisk Analytics - Lab 02",
    page_icon="🎓",
    layout="wide"
)
<<<<<<< HEAD

# ---------------------------------------------------------------
# STYLE: colors, fonts and custom CSS
# ---------------------------------------------------------------
RISK_COLORS = {
    "Low Risk":    {"bg": "#DDF3E8", "fg": "#14664A"},
    "Medium Risk": {"bg": "#FBEFC7", "fg": "#7A5A00"},
    "High Risk":   {"bg": "#F9DAD7", "fg": "#9C2B24"},
}

def inject_css():
    st.markdown(
        """
        <style>
        @import url('https://fonts.googleapis.com/css2?family=Bricolage+Grotesque:wght@500;700;800&family=IBM+Plex+Sans:wght@400;500;600&family=Noto+Sans+Khmer:wght@400;600&display=swap');

        :root {
            --ink: #172A46;
            --paper: #F3F6FA;
            --card: #FFFFFF;
            --cobalt: #2F5BEA;
            --line: #D9E0EA;
            --muted: #5B6B82;
            --low: #1F9D6B;
            --medium: #E0A100;
            --high: #D6453D;
        }

        /* Page */
        .stApp { background: var(--paper); }
        html, body, [class*="css"], .stMarkdown, p, label, li {
            font-family: 'IBM Plex Sans', 'Noto Sans Khmer', sans-serif;
            color: var(--ink);
        }
        h1, h2, h3 {
            font-family: 'Bricolage Grotesque', 'Noto Sans Khmer', sans-serif !important;
            color: var(--ink) !important;
            letter-spacing: -0.02em;
        }
        h1 { font-weight: 800 !important; }
        h2, h3 { font-weight: 700 !important; }
        .block-container { padding-top: 2.2rem; max-width: 1200px; }

        /* Sidebar */
        [data-testid="stSidebar"] { background: var(--ink); }
        [data-testid="stSidebar"] * { color: #E8EEF8 !important; }
        [data-testid="stSidebar"] h1 {
            font-size: 1.5rem;
            color: #FFFFFF !important;
        }
        [data-testid="stSidebar"] [role="radiogroup"] label {
            padding: 0.45rem 0.7rem;
            border-radius: 6px;
            transition: background 0.15s;
        }
        [data-testid="stSidebar"] [role="radiogroup"] label:hover {
            background: rgba(255,255,255,0.08);
        }
        [data-testid="stSidebar"] [role="radiogroup"] label:has(input:checked) {
            background: var(--cobalt);
        }

        /* Metric cards: color stripe on the left */
        [data-testid="stMetric"] {
            background: var(--card);
            border: 1px solid var(--line);
            border-left: 5px solid var(--cobalt);
            border-radius: 8px;
            padding: 0.9rem 1.1rem;
        }
        [data-testid="stMetricLabel"] p { color: var(--muted) !important; font-weight: 500; }
        [data-testid="stMetricValue"] {
            font-family: 'Bricolage Grotesque', sans-serif;
            font-weight: 700;
        }
        /* 4th metric = High Risk -> red stripe */
        [data-testid="stColumn"]:nth-child(4) [data-testid="stMetric"],
        [data-testid="column"]:nth-child(4) [data-testid="stMetric"] {
            border-left-color: var(--high);
        }

        /* Buttons */
        .stButton > button, .stDownloadButton > button, [data-testid="stFormSubmitButton"] > button {
            background: var(--cobalt);
            color: #FFFFFF;
            border: none;
            border-radius: 6px;
            padding: 0.5rem 1.2rem;
            font-weight: 600;
        }
        .stButton > button:hover, .stDownloadButton > button:hover,
        [data-testid="stFormSubmitButton"] > button:hover {
            background: #1F45C4;
            color: #FFFFFF;
        }
        button:focus-visible, input:focus-visible {
            outline: 3px solid #9DB5FF !important;
            outline-offset: 2px;
        }

        /* Form + tables */
        [data-testid="stForm"] {
            background: var(--card);
            border: 1px solid var(--line);
            border-radius: 8px;
            padding: 1.4rem;
        }
        [data-testid="stDataFrame"] {
            border: 1px solid var(--line);
            border-radius: 8px;
            overflow: hidden;
        }

        /* Home hero */
        .hero {
            background: var(--ink);
            border-radius: 10px;
            padding: 2.4rem 2.2rem;
            margin-bottom: 1.4rem;
        }
        .hero h1 { color: #FFFFFF !important; font-size: 2.6rem; margin: 0 0 0.4rem 0; }
        .hero p  { color: #C9D5EA !important; font-size: 1.1rem; margin: 0; max-width: 60ch; }

        /* Risk badge */
        .risk-badge {
            display: inline-block;
            padding: 0.35rem 0.9rem;
            border-radius: 999px;
            font-weight: 600;
        }
        .result-card {
            background: var(--card);
            border: 1px solid var(--line);
            border-radius: 8px;
            padding: 1.2rem 1.4rem;
            margin-top: 1rem;
        }
        .result-card p { margin: 0.2rem 0; }

        /* Respect reduced motion */
        @media (prefers-reduced-motion: reduce) {
            * { transition: none !important; animation: none !important; }
        }
        </style>
        """,
        unsafe_allow_html=True,
    )

def risk_badge(level):
    c = RISK_COLORS[level]
    return f'<span class="risk-badge" style="background:{c["bg"]};color:{c["fg"]}">{level}</span>'

def style_risk_cell(value):
    c = RISK_COLORS.get(value)
    if not c:
        return ""
    return f"background-color: {c['bg']}; color: {c['fg']}; font-weight: 600;"

def styled_table(df):
    """Color the Risk Level column in a dataframe."""
    styler = df.style
    apply_cells = styler.map if hasattr(styler, "map") else styler.applymap
    return apply_cells(style_risk_cell, subset=["Risk Level"])

inject_css()

=======
>>>>>>> 1685622a23834ac02dca56ec4b2d6d45d3f3fe09
#8 Upadate the student dataset
student_df = pd.DataFrame({
    "Student Name": ["Dara", "Sophea", "Vuthy", "Malis", "Rithy", "Sreyneang", "Chan", "Bopha"],
    "Course": ["Python", "Statistics", "Python", "Database", "Web App", "Database", "Python", "Statistics"],
    "Score": [85, 68, 45, 92, 58, 91, 72, 62],
    "Attendance": [90, 75, 50, 95, 60, 94, 80, 88],
    "Study Hours": [12, 8, 3, 15, 5, 14, 9, 7]
})
#9 Add a risk level function
def get_risk_level(score, attendance):
    if score < 60 or attendance < 60:
        return "High Risk"
    elif score < 75 or attendance < 75:
        return "Medium Risk"
    else:
        return "Low Risk"

#10 add the risk level column
student_df["Risk Level"] = student_df.apply(
    lambda row: get_risk_level(row["Score"], row["Attendance"]),
    axis=1
)
# 11 Upadate sidebar navigation
with st.sidebar:
<<<<<<< HEAD
    st.title("🎓 EduRisk Menu")
=======
    st.title("EduRisk Menu")
>>>>>>> 1685622a23834ac02dca56ec4b2d6d45d3f3fe09
    selected_page = st.radio(
        "Select Page",
        ["Home", "Dashboard", "Student Data", "Risk Checker", "About"]
    )

#12 Upadate home page
if selected_page == "Home":
<<<<<<< HEAD
    st.markdown(
        """
        <div class="hero">
            <h1>🎓 EduRisk Analytics</h1>
            <p>Interactive student risk monitoring. Filter by course, score and
            attendance to see who may need support.</p>
        </div>
        """,
        unsafe_allow_html=True,
    )
=======
    st.title("🎓 EduRisk Analytics")
    st.subheader("Interactive Student Risk Monitoring Dashboard")
>>>>>>> 1685622a23834ac02dca56ec4b2d6d45d3f3fe09
    st.write("Welcome to Lab 02.")
    st.write("In this lab, you will use Streamlit widgets to explore student performance data.")
    st.success("Lab 02 app is running successfully!")

#13 Create the dashboard page
elif selected_page == "Dashboard":
    st.title("Interactive Dashboard")

    st.write("Use the filters below to explore student performance.")

    #14 add course filter
<<<<<<< HEAD
    filter_col1, filter_col2 = st.columns(2)

    with filter_col1:
        selected_course = st.selectbox(
            "Select Course",
            ["All"] + list(student_df["Course"].unique())
        )
    #15 Add the risk level filter
    with filter_col2:
        selected_risk = st.selectbox(
            "Select Risk Level",
            ["All", "Low Risk", "Medium Risk", "High Risk"]
        )

    #16 17 add the minimum attendance and score filters
    slider_col1, slider_col2 = st.columns(2)

    with slider_col1:
        min_attendance = st.slider("Minimum Attendance", 0, 100, 0)

    with slider_col2:
        min_score = st.slider("Minimum Score", 0, 100, 0)
=======
    selected_course = st.selectbox(
        "Select Course",
        ["All"] + list(student_df["Course"].unique())
    )
    #15 Add the risk level filter
    selected_risk = st.selectbox(
        "Select Risk Level",
        ["All", "Low Risk", "Medium Risk", "High Risk"]
    )

    #16 17 add the minimum attendance and score filters
    min_attendance = st.slider(
        "Minimum Attendance",
        0,
        100,
        0
    )

    min_score = st.slider(
        "Minimum Score",
        0,
        100,
        0
    )
>>>>>>> 1685622a23834ac02dca56ec4b2d6d45d3f3fe09

    #18 add filtering logic
    filtered_df = student_df.copy()

    if selected_course != "All":
        filtered_df = filtered_df[filtered_df["Course"] == selected_course]

    if selected_risk != "All":
        filtered_df = filtered_df[filtered_df["Risk Level"] == selected_risk]

    filtered_df = filtered_df[
        filtered_df["Attendance"] >= min_attendance
    ]

    filtered_df = filtered_df[
        filtered_df["Score"] >= min_score
    ]
    #19 add metrics calculations
    total_students = len(filtered_df)

    if len(filtered_df) > 0:
        average_score = filtered_df["Score"].mean()
        average_attendance = filtered_df["Attendance"].mean()
    else:
        average_score = 0
        average_attendance = 0

    high_risk_students = filtered_df[
        filtered_df["Risk Level"] == "High Risk"
    ].shape[0]

    st.subheader("Dashboard Metrics")

    col1, col2, col3, col4 = st.columns(4)

    with col1:
        st.metric("Students", total_students)

    with col2:
        st.metric("Average Score", round(average_score, 2))

    with col3:
        st.metric("Average Attendance", f"{round(average_attendance, 2)}%")

    with col4:
        st.metric("High Risk", high_risk_students)

    #20 add show or Hide Dataset checkbox
    show_data = st.checkbox("Show Filtered Dataset", True)

<<<<<<< HEAD
    if show_data:
        st.subheader("Filtered Student Dataset")
        st.dataframe(styled_table(filtered_df), use_container_width=True, hide_index=True)

        #21 Add download button
=======
    
    if show_data:
        st.subheader("Filtered Student Dataset")
        st.dataframe(filtered_df)

        #21 Add download button 
>>>>>>> 1685622a23834ac02dca56ec4b2d6d45d3f3fe09
        csv = filtered_df.to_csv(index=False)

        st.download_button(
            label="Download Filtered Data",
            data=csv,
            file_name="filtered_student_data.csv",
            mime="text/csv"
        )
    else:
        st.info("Filtered dataset is hidden.")
    #22 Add student score chart
    st.subheader("Charts")

    chart_col1, chart_col2 = st.columns(2)

    with chart_col1:
        st.write("Student Scores")

        if len(filtered_df) > 0:
            score_chart = filtered_df.set_index("Student Name")["Score"]
<<<<<<< HEAD
            st.bar_chart(score_chart, color="#2F5BEA")
        else:
            st.warning("No students match these filters. Lower the minimum score or attendance.")
=======
            st.bar_chart(score_chart)
        else:
            st.warning("No data available for score chart.")
>>>>>>> 1685622a23834ac02dca56ec4b2d6d45d3f3fe09
    #add risk level count chart
    with chart_col2:
        st.write("Risk Level Count")

        if len(filtered_df) > 0:
            risk_count = filtered_df["Risk Level"].value_counts()
<<<<<<< HEAD
            st.bar_chart(risk_count, color="#172A46")
        else:
            st.warning("No students match these filters. Lower the minimum score or attendance.")
=======
            st.bar_chart(risk_count)
        else:
            st.warning("No data available for risk chart.")
>>>>>>> 1685622a23834ac02dca56ec4b2d6d45d3f3fe09

#24 update the student data page
elif selected_page == "Student Data":
    st.title("Student Data")

    total_students = len(student_df)
    average_score = student_df["Score"].mean()
    average_attendance = student_df["Attendance"].mean()
    high_risk_students = student_df[
        student_df["Risk Level"] == "High Risk"
    ].shape[0]

    col1, col2, col3, col4 = st.columns(4)

    with col1:
        st.metric("Total Students", total_students)

    with col2:
        st.metric("Average Score", round(average_score, 2))

    with col3:
        st.metric("Average Attendance", f"{round(average_attendance, 2)}%")

    with col4:
        st.metric("High Risk Students", high_risk_students)

    st.subheader("Full Student Dataset")
<<<<<<< HEAD
    st.dataframe(styled_table(student_df), use_container_width=True, hide_index=True)
=======
    st.dataframe(student_df)
>>>>>>> 1685622a23834ac02dca56ec4b2d6d45d3f3fe09
#25 Create the risk checker page
elif selected_page == "Risk Checker":
    st.title("Single Student Risk Checker")

    with st.form("risk_checker_form"):
        input_name = st.text_input("Student Name")
<<<<<<< HEAD
        form_col1, form_col2 = st.columns(2)
        with form_col1:
            input_score = st.number_input("Score", 0, 100, 50)
        with form_col2:
            input_attendance = st.number_input("Attendance", 0, 100, 50)
=======
        input_score = st.number_input("Score", 0, 100, 50)
        input_attendance = st.number_input("Attendance", 0, 100, 50)
>>>>>>> 1685622a23834ac02dca56ec4b2d6d45d3f3fe09
        submitted = st.form_submit_button("Check Risk")

    if submitted:
        risk_result = get_risk_level(input_score, input_attendance)

<<<<<<< HEAD
        st.markdown(
            f"""
            <div class="result-card">
                <p><b>Student Name:</b> {input_name or "Not provided"}</p>
                <p><b>Score:</b> {input_score}</p>
                <p><b>Attendance:</b> {input_attendance}%</p>
                <p style="margin-top:0.8rem">{risk_badge(risk_result)}</p>
            </div>
            """,
            unsafe_allow_html=True,
        )
=======
        st.write("Student Name:", input_name)
        st.write("Score:", input_score)
        st.write("Attendance:", input_attendance)

        if risk_result == "Low Risk":
            st.success("Risk Level: Low Risk")
        elif risk_result == "Medium Risk":
            st.warning("Risk Level: Medium Risk")
        else:
            st.error("Risk Level: High Risk")
>>>>>>> 1685622a23834ac02dca56ec4b2d6d45d3f3fe09
#26 update the about page
else:
    st.title("About")
    st.write("This app is part of Lab 02.")
    st.write("Course: Web App Development for Data Science")
    st.write("Project Theme: EduRisk Analytics")
    st.write("Topic: Streamlit Interactive Dashboard")
<<<<<<< HEAD
    st.info("Ethics Reminder: Risk prediction should support students, not punish them.")
=======
    st.info("Ethics Reminder: Risk prediction should support students, not punish them.")
>>>>>>> 1685622a23834ac02dca56ec4b2d6d45d3f3fe09
