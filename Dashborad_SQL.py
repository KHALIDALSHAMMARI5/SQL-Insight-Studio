import streamlit as st
import pandas as pd
import plotly.express as px
import re
import numpy as np
from datetime import datetime

# =========================================================
# PAGE CONFIG
# =========================================================
st.set_page_config(
    page_title="Employees SQL Analytics",
    page_icon="📊",
    layout="wide",
    initial_sidebar_state="expanded"
)

# =========================================================
# CSS
# =========================================================
st.markdown("""
<style>
.block-container {
    padding-top: 1.5rem;
    padding-bottom: 3rem;
}

[data-testid="stMetric"] {
    background: rgba(128,128,128,0.07);
    border: 1px solid rgba(128,128,128,0.15);
    padding: 18px;
    border-radius: 14px;
}

.main-title {
    font-size: 38px;
    font-weight: 800;
    margin-bottom: 0;
}

.sub-title {
    color: #8b8b8b;
    font-size: 16px;
    margin-bottom: 25px;
}
</style>
""", unsafe_allow_html=True)

# =========================================================
# HEADER
# =========================================================
st.markdown(
    '<div class="main-title"> Employees SQL Analytics</div>',
    unsafe_allow_html=True
)

st.markdown(
    '<div class="sub-title">'
    'Interactive HR analytics generated from your SQL database script.'
    '</div>',
    unsafe_allow_html=True
)

# =========================================================
# FILE UPLOAD
# =========================================================
st.sidebar.title("📂 SQL Database")

uploaded_file = st.sidebar.file_uploader(
    "Choose SQL file",
    type=["sql", "txt"]
)

if uploaded_file is None:
    st.info("👈 Upload Employees-SQL-Database.sql to start the analysis.")
    st.stop()

sql_text = uploaded_file.getvalue().decode("utf-8", errors="ignore")

st.sidebar.success("SQL file loaded successfully")

# =========================================================
# BASIC SQL VALIDATION
# =========================================================
required_tables = [
    "Employees",
    "Departments",
    "Jobs"
]

missing_tables = []

for table in required_tables:
    pattern = rf"CREATE\s+TABLE\s+{table}\b"

    if not re.search(pattern, sql_text, re.IGNORECASE):
        missing_tables.append(table)

if missing_tables:
    st.error(
        "The SQL file does not contain the required tables: "
        + ", ".join(missing_tables)
    )
    st.stop()

# =========================================================
# EXTRACT EMPLOYEE COUNT FROM SQL
# =========================================================
employee_count_match = re.search(
    r"WHILE\s+@i\s*<=\s*(\d+)",
    sql_text,
    re.IGNORECASE
)

if employee_count_match:
    employee_count = int(employee_count_match.group(1))
else:
    employee_count = 50

# =========================================================
# REFERENCE DATA FROM YOUR SQL SCRIPT
# =========================================================
departments = [
    "Executive Management",
    "Human Resources",
    "Information Technology",
    "Finance",
    "Accounting",
    "Sales",
    "Marketing",
    "Procurement",
    "Operations",
    "Customer Service",
    "Quality Assurance",
    "Cyber Security"
]

department_locations = [
    "Riyadh",
    "Riyadh",
    "Riyadh",
    "Riyadh",
    "Jeddah",
    "Jeddah",
    "Riyadh",
    "Dammam",
    "Dammam",
    "Jeddah",
    "Riyadh",
    "Riyadh"
]

department_budgets = [
    5000000,
    1200000,
    3500000,
    2500000,
    1800000,
    4000000,
    2200000,
    1500000,
    5000000,
    1600000,
    1400000,
    2800000
]

jobs = [
    "Chief Executive Officer",
    "Chief Financial Officer",
    "HR Manager",
    "HR Specialist",
    "IT Manager",
    "Business Analyst",
    "Data Analyst",
    "Software Engineer",
    "Database Administrator",
    "Network Engineer",
    "Cyber Security Analyst",
    "Finance Manager",
    "Accountant",
    "Financial Analyst",
    "Sales Manager",
    "Sales Executive",
    "Marketing Specialist",
    "Procurement Officer",
    "Operations Supervisor",
    "Customer Service Representative"
]

first_names = [
    "John",
    "Michael",
    "David",
    "James",
    "Robert",
    "William",
    "Daniel",
    "Joseph",
    "Thomas",
    "Christopher"
]

last_names = [
    "Smith",
    "Johnson",
    "Brown",
    "Davis",
    "Wilson",
    "Miller",
    "Moore",
    "Taylor",
    "Anderson",
    "Thomas"
]

cities = [
    "Riyadh",
    "Jeddah",
    "Dammam",
    "Khobar",
    "Makkah",
    "Madinah",
    "Abha",
    "Tabuk"
]

# =========================================================
# BUILD EMPLOYEE DATA
# Mirrors the logic in the uploaded SQL script
# =========================================================
@st.cache_data
def build_employees(count):

    rows = []

    today = pd.Timestamp.today().normalize()

    for i in range(1, count + 1):

        employee_id = 1000 + i

        first_name = first_names[(i - 1) % 10]
        last_name = last_names[(i - 1) % 10]

        department_id = ((i - 1) % 12) + 1
        job_id = ((i - 1) % 20) + 1

        city = cities[(i - 1) % 8]

        salary = 5000 + ((i - 1) % 10) * 750

        age_years = 22 + (i % 18)

        birth_date = today - pd.DateOffset(years=age_years)

        hire_date = today - pd.Timedelta(days=i * 45)

        manager_id = (
            None
            if i <= 5
            else 1000 + (((i - 1) % 5) + 1)
        )

        rows.append({
            "EmployeeID": employee_id,
            "FirstName": first_name,
            "LastName": last_name,
            "FullName": f"{first_name} {last_name}",
            "BirthDate": birth_date.date(),
            "HireDate": hire_date.date(),
            "Email": f"{first_name.lower()}{i}@company.com",
            "City": city,
            "Country": "Saudi Arabia",
            "DepartmentID": department_id,
            "Department": departments[department_id - 1],
            "JobID": job_id,
            "JobTitle": jobs[job_id - 1],
            "ManagerID": manager_id,
            "BasicSalary": salary,
            "EmploymentStatus": "Active"
        })

    return pd.DataFrame(rows)


df = build_employees(employee_count)

# =========================================================
# BUILD OPERATIONAL DATA
# Payroll / Attendance / Performance
# =========================================================

@st.cache_data
def build_operational_data(employees):

    # ثابت لضمان أن نفس الملف يعطي نفس النتائج
    rng = np.random.default_rng(42)

    # =====================================================
    # PAYROLL
    # =====================================================

    payroll_rows = []

    for _, employee in employees.iterrows():

        employee_id = employee["EmployeeID"]
        basic_salary = employee["BasicSalary"]

        for month in range(1, 5):

            housing = basic_salary * 0.25
            transport = 800

            bonus = int(rng.integers(0, 1501))
            deduction = int(rng.integers(0, 601))

            net_salary = (
                basic_salary
                + housing
                + transport
                + bonus
                - deduction
            )

            payroll_rows.append({

                "EmployeeID": employee_id,
                "PayrollMonth": month,
                "PayrollYear": 2025,

                "BasicSalary": basic_salary,
                "HousingAllowance": housing,
                "TransportationAllowance": transport,

                "Bonus": bonus,
                "Deduction": deduction,

                "NetSalary": net_salary
            })

    payroll = pd.DataFrame(payroll_rows)

    # =====================================================
    # ATTENDANCE
    # =====================================================

    attendance_rows = []

    statuses = [
        "Present",
        "Late",
        "Remote",
        "Absent"
    ]

    today = pd.Timestamp.today().normalize()

    for counter in range(1, 201):

        employee_id = (
            1000
            + ((counter - 1) % len(employees))
            + 1
        )

        attendance_date = (
            today
            - pd.Timedelta(
                days=((counter - 1) % 30)
            )
        )

        late_minutes = int(
            rng.integers(0, 31)
        )

        status = statuses[
            int(rng.integers(0, 4))
        ]

        attendance_rows.append({

            "EmployeeID":
                employee_id,

            "AttendanceDate":
                attendance_date.date(),

            "LateMinutes":
                late_minutes,

            "Status":
                status
        })

    attendance = pd.DataFrame(
        attendance_rows
    )

    # =====================================================
    # PERFORMANCE REVIEWS
    # =====================================================

    performance_rows = []

    comments = [
        "Excellent performance",
        "Very good performance",
        "Meets expectations",
        "Needs improvement",
        "Outstanding contribution"
    ]

    for counter in range(1, 101):

        employee_id = (
            1000
            + ((counter - 1) % len(employees))
            + 1
        )

        kpi = int(
            rng.integers(70, 101)
        )

        rating = round(
            float(
                rng.uniform(3, 5)
            ),
            2
        )

        performance_rows.append({

            "EmployeeID":
                employee_id,

            "KPI":
                kpi,

            "Rating":
                rating,

            "Comments":
                comments[
                    (counter - 1) % 5
                ]
        })

    performance = pd.DataFrame(
        performance_rows
    )

    return (
        payroll,
        attendance,
        performance
    )


payroll_df, attendance_df, performance_df = (
    build_operational_data(df)
)
# =========================================================
# V3 DATA
# Leaves / Training / Projects / Assets
# =========================================================
@st.cache_data
def build_v3_data(employees):
    rng = np.random.default_rng(123)
    today = pd.Timestamp.today().normalize()
    employee_ids = employees["EmployeeID"].tolist()

    # LEAVES - mirrors the SQL generator (100 rows)
    leave_types = ["Annual Leave", "Sick Leave", "Emergency Leave", "Unpaid Leave"]
    leave_reasons = ["Annual vacation", "Medical leave", "Family emergency", "Personal leave"]
    approval_statuses = ["Approved", "Pending", "Rejected"]
    leave_rows = []
    for counter in range(1, 101):
        leave_type_id = ((counter - 1) % 4) + 1
        days = int(rng.integers(1, 11))
        start_date = today - pd.Timedelta(days=int(rng.integers(0, 365)))
        leave_rows.append({
            "LeaveID": counter,
            "EmployeeID": employee_ids[(counter - 1) % len(employee_ids)],
            "LeaveType": leave_types[leave_type_id - 1],
            "StartDate": start_date.date(),
            "EndDate": (start_date + pd.Timedelta(days=days)).date(),
            "LeaveDays": days,
            "Reason": leave_reasons[leave_type_id - 1],
            "ApprovalStatus": approval_statuses[int(rng.integers(0, 3))]
        })
    leaves = pd.DataFrame(leave_rows)

    # TRAINING - 150 employee-training records
    courses = [
        (1, "SQL Server Fundamentals", "Microsoft", 5, 2500),
        (2, "Advanced SQL", "Microsoft", 7, 3500),
        (3, "Python for Data Analysis", "Coursera", 10, 4200),
        (4, "Power BI Essentials", "Microsoft", 4, 2200),
        (5, "Advanced Excel", "Microsoft", 3, 1800),
        (6, "PMP", "PMI", 15, 8500),
        (7, "Agile and Scrum", "Scrum.org", 3, 2500),
        (8, "Leadership Skills", "Udemy", 2, 1200),
        (9, "Communication Skills", "Udemy", 2, 900),
        (10, "Cyber Security Awareness", "Cisco", 2, 1500),
        (11, "Cloud Computing Fundamentals", "AWS", 5, 3000),
        (12, "Data Governance", "Microsoft", 4, 2800),
        (13, "Business Analysis Fundamentals", "IIBA", 5, 3200),
        (14, "Financial Modeling with Excel", "Udemy", 4, 2100),
        (15, "HR Analytics", "Coursera", 5, 2600),
        (16, "Customer Service Excellence", "Udemy", 2, 1000),
        (17, "Negotiation Skills", "Udemy", 2, 1100),
        (18, "Time Management", "Udemy", 1, 500),
        (19, "Presentation Skills", "Udemy", 2, 800),
        (20, "Database Performance Tuning", "Microsoft", 5, 4000),
    ]
    course_map = {x[0]: x for x in courses}
    training_rows = []
    for counter in range(1, 151):
        course_id = ((counter - 1) % 20) + 1
        _, course, provider, duration, cost = course_map[course_id]
        score = int(rng.integers(60, 101))
        training_rows.append({
            "TrainingID": counter,
            "EmployeeID": employee_ids[(counter - 1) % len(employee_ids)],
            "CourseID": course_id, "CourseName": course, "Provider": provider,
            "DurationDays": duration, "Cost": cost, "Score": score,
            "TrainingDate": (today - pd.Timedelta(days=int(rng.integers(0, 730)))).date(),
            "Result": "Pass" if score >= 70 else "Fail"
        })
    training = pd.DataFrame(training_rows)

    # PROJECT ASSIGNMENTS - 80 rows across the 15 projects in the SQL script
    project_names = [
        "ERP Implementation", "CRM Upgrade", "Data Warehouse Project", "AI Traffic Monitoring",
        "HR Digital Transformation", "Cyber Security Enhancement", "Cloud Migration",
        "Customer Portal Development", "Mobile Application Development",
        "Network Infrastructure Upgrade", "Sales Analytics Platform", "Finance Automation System",
        "Quality Management System", "Supplier Management Portal", "Employee Self-Service Portal"
    ]
    roles = ["Project Manager", "Business Analyst", "Software Engineer", "QA Engineer", "Database Administrator", "Team Member"]
    project_rows = []
    for counter in range(1, 81):
        project_id = ((counter - 1) % 15) + 1
        project_rows.append({
            "AssignmentID": counter,
            "EmployeeID": employee_ids[(counter - 1) % len(employee_ids)],
            "ProjectID": project_id, "ProjectName": project_names[project_id - 1],
            "Role": roles[(counter - 1) % len(roles)],
            "AssignedDate": (today - pd.Timedelta(days=int(rng.integers(0, 365)))).date()
        })
    projects = pd.DataFrame(project_rows)

    # ASSETS - 75 assets and 60 employee assignments
    asset_types = ["Laptop", "Monitor", "Keyboard", "Mouse", "Headset", "Docking Station", "Printer", "Mobile Phone", "Tablet", "Access Card"]
    asset_statuses = ["In Use", "Available", "Maintenance", "Retired"]
    asset_rows = []
    for counter in range(1, 76):
        asset_rows.append({
            "AssetID": counter, "AssetName": asset_types[(counter - 1) % 10],
            "SerialNumber": f"SN-{counter:05d}",
            "PurchaseDate": (today - pd.Timedelta(days=int(rng.integers(0, 1000)))).date(),
            "AssetStatus": asset_statuses[(counter - 1) % 4]
        })
    assets = pd.DataFrame(asset_rows)

    employee_asset_rows = []
    for counter in range(1, 61):
        assigned_date = today - pd.Timedelta(days=int(rng.integers(0, 300)))
        returned = counter % 5 == 0
        employee_asset_rows.append({
            "EmployeeAssetID": counter,
            "EmployeeID": employee_ids[(counter - 1) % len(employee_ids)],
            "AssetID": counter, "AssignedDate": assigned_date.date(),
            "ReturnedDate": (today - pd.Timedelta(days=int(rng.integers(0, 50)))).date() if returned else None
        })
    employee_assets = pd.DataFrame(employee_asset_rows)
    return leaves, training, projects, assets, employee_assets


leaves_df, training_df, projects_df, assets_df, employee_assets_df = build_v3_data(df)

# =========================================================
# SIDEBAR FILTERS
# =========================================================
st.sidebar.divider()

st.sidebar.header("🔎 Filters")

search = st.sidebar.text_input(
    "Search Employee",
    placeholder="Name or Employee ID"
)

selected_departments = st.sidebar.multiselect(
    "Department",
    sorted(df["Department"].unique())
)

selected_jobs = st.sidebar.multiselect(
    "Job Title",
    sorted(df["JobTitle"].unique())
)

selected_cities = st.sidebar.multiselect(
    "City",
    sorted(df["City"].unique())
)

selected_status = st.sidebar.multiselect(
    "Employment Status",
    sorted(df["EmploymentStatus"].unique())
)

min_salary = int(df["BasicSalary"].min())
max_salary = int(df["BasicSalary"].max())

salary_range = st.sidebar.slider(
    "Salary Range",
    min_value=min_salary,
    max_value=max_salary,
    value=(min_salary, max_salary),
    step=250
)

# =========================================================
# FILTER DATA
# =========================================================
filtered_df = df.copy()

if selected_departments:
    filtered_df = filtered_df[
        filtered_df["Department"].isin(selected_departments)
    ]

if selected_jobs:
    filtered_df = filtered_df[
        filtered_df["JobTitle"].isin(selected_jobs)
    ]

if selected_cities:
    filtered_df = filtered_df[
        filtered_df["City"].isin(selected_cities)
    ]

if selected_status:
    filtered_df = filtered_df[
        filtered_df["EmploymentStatus"].isin(selected_status)
    ]

filtered_df = filtered_df[
    filtered_df["BasicSalary"].between(
        salary_range[0],
        salary_range[1]
    )
]

if search:

    search_lower = search.lower()

    filtered_df = filtered_df[
        filtered_df["FullName"]
        .str.lower()
        .str.contains(search_lower, na=False)
        |
        filtered_df["EmployeeID"]
        .astype(str)
        .str.contains(search_lower, na=False)
    ]

# =========================================================
# TABS
# =========================================================
(
    tab_dashboard,
    tab_employees,
    tab_payroll,
    tab_attendance,
    tab_leaves,
    tab_training,
    tab_performance,
    tab_projects,
    tab_assets,
    tab_salary,
    tab_sql
) = st.tabs([

    "📊 Executive Dashboard",
    "👥 Employees",
    "💵 Payroll",
    "⏱ Attendance",
    "🏖 Leaves",
    "🎓 Training",
    "⭐ Performance",
    "📁 Projects",
    "💻 Assets",
    "💰 Salary Analysis",
    "🗄 SQL Analysis"

])

# =========================================================
# DASHBOARD
# =========================================================
with tab_dashboard:

    st.subheader("Key Performance Indicators")

    if filtered_df.empty:
        st.warning("No employees match the selected filters.")

    else:

        total_employees = len(filtered_df)
        total_departments = filtered_df["Department"].nunique()
        avg_salary = filtered_df["BasicSalary"].mean()
        total_salary = filtered_df["BasicSalary"].sum()

        c1, c2, c3, c4 = st.columns(4)

        c1.metric(
            "Employees",
            f"{total_employees:,}"
        )

        c2.metric(
            "Departments",
            f"{total_departments:,}"
        )

        c3.metric(
            "Average Salary",
            f"{avg_salary:,.0f} SAR"
        )

        c4.metric(
            "Total Basic Salary",
            f"{total_salary:,.0f} SAR"
        )

        st.divider()

        # =====================================================
        # ROW 1
        # =====================================================
        col1, col2 = st.columns(2)

        with col1:

            dept_count = (
                filtered_df
                .groupby("Department")
                .size()
                .reset_index(name="Employees")
                .sort_values(
                    "Employees",
                    ascending=True
                )
            )

            fig = px.bar(
                dept_count,
                x="Employees",
                y="Department",
                orientation="h",
                title="Employees by Department",
                text="Employees"
            )

            fig.update_layout(
                height=500
            )

            st.plotly_chart(
                fig,
                use_container_width=True
            )

        with col2:

            city_count = (
                filtered_df
                .groupby("City")
                .size()
                .reset_index(name="Employees")
            )

            fig = px.pie(
                city_count,
                names="City",
                values="Employees",
                hole=0.45,
                title="Employees by City"
            )

            fig.update_layout(
                height=500
            )

            st.plotly_chart(
                fig,
                use_container_width=True
            )

        # =====================================================
        # ROW 2
        # =====================================================
        col1, col2 = st.columns(2)

        with col1:

            salary_by_department = (
                filtered_df
                .groupby("Department", as_index=False)
                ["BasicSalary"]
                .mean()
                .sort_values(
                    "BasicSalary",
                    ascending=True
                )
            )

            fig = px.bar(
                salary_by_department,
                x="BasicSalary",
                y="Department",
                orientation="h",
                title="Average Salary by Department",
                text_auto=",.0f"
            )

            fig.update_layout(
                height=500,
                xaxis_title="Average Salary (SAR)"
            )

            st.plotly_chart(
                fig,
                use_container_width=True
            )

        with col2:

            job_count = (
                filtered_df
                .groupby("JobTitle")
                .size()
                .reset_index(name="Employees")
                .sort_values(
                    "Employees",
                    ascending=True
                )
            )

            fig = px.bar(
                job_count,
                x="Employees",
                y="JobTitle",
                orientation="h",
                title="Employees by Job Title"
            )

            fig.update_layout(
                height=500
            )

            st.plotly_chart(
                fig,
                use_container_width=True
            )

        # =====================================================
        # SALARY DISTRIBUTION
        # =====================================================
        st.subheader("Salary Distribution")

        fig = px.histogram(
            filtered_df,
            x="BasicSalary",
            nbins=10,
            title="Employee Salary Distribution",
            labels={
                "BasicSalary": "Basic Salary (SAR)"
            }
        )

        st.plotly_chart(
            fig,
            use_container_width=True
        )

# =========================================================
# EMPLOYEE TAB
# =========================================================
with tab_employees:

    st.subheader("Employee Directory")

    st.caption(
        f"Showing {len(filtered_df)} of {len(df)} employees"
    )

    display_columns = [
        "EmployeeID",
        "FullName",
        "Department",
        "JobTitle",
        "City",
        "BasicSalary",
        "HireDate",
        "EmploymentStatus"
    ]

    st.dataframe(
        filtered_df[display_columns]
        .sort_values("EmployeeID"),
        use_container_width=True,
        hide_index=True
    )

    # =====================================================
    # DOWNLOAD
    # =====================================================
    csv = filtered_df.to_csv(
        index=False
    ).encode("utf-8")

    st.download_button(
        "⬇ Download Filtered Data",
        csv,
        "employees_filtered.csv",
        "text/csv"
    )
# =========================================================
# PAYROLL
# =========================================================

with tab_payroll:

    st.subheader("💵 Payroll Analytics")

    payroll_filtered = payroll_df[
        payroll_df["EmployeeID"].isin(
            filtered_df["EmployeeID"]
        )
    ]

    if payroll_filtered.empty:

        st.warning(
            "No payroll records match the selected filters."
        )

    else:

        total_payroll = (
            payroll_filtered["NetSalary"].sum()
        )

        average_net_salary = (
            payroll_filtered["NetSalary"].mean()
        )

        total_bonus = (
            payroll_filtered["Bonus"].sum()
        )

        total_deductions = (
            payroll_filtered["Deduction"].sum()
        )

        c1, c2, c3, c4 = st.columns(4)

        c1.metric(
            "Total Payroll",
            f"{total_payroll:,.0f} SAR"
        )

        c2.metric(
            "Average Net Salary",
            f"{average_net_salary:,.0f} SAR"
        )

        c3.metric(
            "Total Bonuses",
            f"{total_bonus:,.0f} SAR"
        )

        c4.metric(
            "Total Deductions",
            f"{total_deductions:,.0f} SAR"
        )

        # ---------------------------------------------
        # Monthly Payroll
        # ---------------------------------------------

        monthly_payroll = (
            payroll_filtered
            .groupby("PayrollMonth")
            .agg(
                NetSalary=("NetSalary", "sum"),
                Bonus=("Bonus", "sum"),
                Deduction=("Deduction", "sum")
            )
            .reset_index()
        )

        fig = px.line(

            monthly_payroll,

            x="PayrollMonth",

            y="NetSalary",

            markers=True,

            title="Monthly Payroll Cost"
        )

        fig.update_layout(
            xaxis_title="Month",
            yaxis_title="Payroll Cost (SAR)"
        )

        st.plotly_chart(
            fig,
            use_container_width=True
        )

        col1, col2 = st.columns(2)

        # ---------------------------------------------
        # BONUS
        # ---------------------------------------------

        with col1:

            bonus_employee = (
                payroll_filtered
                .groupby("EmployeeID")
                ["Bonus"]
                .sum()
                .reset_index()
            )

            bonus_employee = (
                bonus_employee
                .merge(
                    df[
                        [
                            "EmployeeID",
                            "FullName"
                        ]
                    ],
                    on="EmployeeID"
                )
                .sort_values(
                    "Bonus",
                    ascending=False
                )
                .head(10)
            )

            fig = px.bar(

                bonus_employee,

                x="Bonus",
                y="FullName",

                orientation="h",

                title="Top 10 Employees by Bonus"
            )

            st.plotly_chart(
                fig,
                use_container_width=True
            )

        # ---------------------------------------------
        # DEDUCTIONS
        # ---------------------------------------------

        with col2:

            deduction_employee = (
                payroll_filtered
                .groupby("EmployeeID")
                ["Deduction"]
                .sum()
                .reset_index()
            )

            deduction_employee = (
                deduction_employee
                .merge(
                    df[
                        [
                            "EmployeeID",
                            "FullName"
                        ]
                    ],
                    on="EmployeeID"
                )
                .sort_values(
                    "Deduction",
                    ascending=False
                )
                .head(10)
            )

            fig = px.bar(

                deduction_employee,

                x="Deduction",
                y="FullName",

                orientation="h",

                title="Top 10 Employee Deductions"
            )

            st.plotly_chart(
                fig,
                use_container_width=True
            )

# =========================================================
# ATTENDANCE
# =========================================================

with tab_attendance:

    st.subheader("⏱ Attendance Analytics")

    attendance_filtered = attendance_df[
        attendance_df["EmployeeID"].isin(
            filtered_df["EmployeeID"]
        )
    ]

    if attendance_filtered.empty:

        st.warning(
            "No attendance records match the filters."
        )

    else:

        total_records = len(
            attendance_filtered
        )

        present = (
            attendance_filtered[
                attendance_filtered["Status"]
                == "Present"
            ].shape[0]
        )

        absent = (
            attendance_filtered[
                attendance_filtered["Status"]
                == "Absent"
            ].shape[0]
        )

        average_late = (
            attendance_filtered[
                "LateMinutes"
            ].mean()
        )

        c1, c2, c3, c4 = st.columns(4)

        c1.metric(
            "Attendance Records",
            f"{total_records:,}"
        )

        c2.metric(
            "Present",
            f"{present:,}"
        )

        c3.metric(
            "Absent",
            f"{absent:,}"
        )

        c4.metric(
            "Average Late",
            f"{average_late:.1f} min"
        )

        col1, col2 = st.columns(2)

        # ---------------------------------------------
        # STATUS
        # ---------------------------------------------

        with col1:

            status_count = (
                attendance_filtered[
                    "Status"
                ]
                .value_counts()
                .reset_index()
            )

            status_count.columns = [
                "Status",
                "Records"
            ]

            fig = px.pie(

                status_count,

                names="Status",

                values="Records",

                hole=0.45,

                title="Attendance Status"
            )

            st.plotly_chart(
                fig,
                use_container_width=True
            )

        # ---------------------------------------------
        # LATE EMPLOYEES
        # ---------------------------------------------

        with col2:

            late = (
                attendance_filtered
                .groupby("EmployeeID")
                ["LateMinutes"]
                .sum()
                .reset_index()
            )

            late = (
                late
                .merge(
                    df[
                        [
                            "EmployeeID",
                            "FullName"
                        ]
                    ],
                    on="EmployeeID"
                )
                .sort_values(
                    "LateMinutes",
                    ascending=False
                )
                .head(10)
            )

            fig = px.bar(

                late,

                x="LateMinutes",

                y="FullName",

                orientation="h",

                title="Top 10 Employees by Late Minutes"
            )

            st.plotly_chart(
                fig,
                use_container_width=True
            )
# =========================================================
# LEAVES
# =========================================================
with tab_leaves:
    st.subheader("🏖 Leave Analytics")
    leaves_filtered = leaves_df[leaves_df["EmployeeID"].isin(filtered_df["EmployeeID"])]
    if leaves_filtered.empty:
        st.warning("No leave records match the selected filters.")
    else:
        c1, c2, c3, c4 = st.columns(4)
        c1.metric("Leave Requests", f"{len(leaves_filtered):,}")
        c2.metric("Approved", f"{(leaves_filtered['ApprovalStatus'] == 'Approved').sum():,}")
        c3.metric("Pending", f"{(leaves_filtered['ApprovalStatus'] == 'Pending').sum():,}")
        c4.metric("Total Leave Days", f"{leaves_filtered['LeaveDays'].sum():,}")
        col1, col2 = st.columns(2)
        with col1:
            fig = px.pie(leaves_filtered, names="LeaveType", hole=0.45, title="Leave Requests by Type")
            st.plotly_chart(fig, use_container_width=True)
        with col2:
            approval = leaves_filtered["ApprovalStatus"].value_counts().reset_index()
            approval.columns = ["ApprovalStatus", "Requests"]
            fig = px.bar(approval, x="ApprovalStatus", y="Requests", title="Leave Approval Status")
            st.plotly_chart(fig, use_container_width=True)
        leave_summary = leaves_filtered.groupby("EmployeeID").agg(LeaveRequests=("LeaveID","count"), LeaveDays=("LeaveDays","sum")).reset_index().merge(df[["EmployeeID","FullName","Department"]], on="EmployeeID")
        st.dataframe(leave_summary.sort_values("LeaveDays", ascending=False), use_container_width=True, hide_index=True)

# =========================================================
# TRAINING
# =========================================================
with tab_training:
    st.subheader("🎓 Training Analytics")
    training_filtered = training_df[training_df["EmployeeID"].isin(filtered_df["EmployeeID"])]
    if training_filtered.empty:
        st.warning("No training records match the selected filters.")
    else:
        c1, c2, c3, c4 = st.columns(4)
        c1.metric("Training Records", f"{len(training_filtered):,}")
        c2.metric("Employees Trained", f"{training_filtered['EmployeeID'].nunique():,}")
        c3.metric("Average Score", f"{training_filtered['Score'].mean():.1f}")
        c4.metric("Training Cost", f"{training_filtered['Cost'].sum():,.0f} SAR")
        col1, col2 = st.columns(2)
        with col1:
            fig = px.pie(training_filtered, names="Result", hole=0.45, title="Training Results")
            st.plotly_chart(fig, use_container_width=True)
        with col2:
            provider = training_filtered.groupby("Provider", as_index=False)["TrainingID"].count().rename(columns={"TrainingID":"Records"})
            fig = px.bar(provider, x="Provider", y="Records", title="Training by Provider")
            st.plotly_chart(fig, use_container_width=True)
        course_summary = training_filtered.groupby(["CourseName","Provider"]).agg(Participants=("EmployeeID","count"), AverageScore=("Score","mean"), TotalCost=("Cost","sum")).reset_index()
        st.dataframe(course_summary.sort_values("Participants", ascending=False), use_container_width=True, hide_index=True)

# =========================================================
# PROJECTS
# =========================================================
with tab_projects:
    st.subheader("📁 Project Analytics")
    projects_filtered = projects_df[projects_df["EmployeeID"].isin(filtered_df["EmployeeID"])]
    if projects_filtered.empty:
        st.warning("No project assignments match the selected filters.")
    else:
        c1, c2, c3, c4 = st.columns(4)
        c1.metric("Assignments", f"{len(projects_filtered):,}")
        c2.metric("Projects", f"{projects_filtered['ProjectID'].nunique():,}")
        c3.metric("Employees", f"{projects_filtered['EmployeeID'].nunique():,}")
        avg_projects = projects_filtered.groupby("EmployeeID")["ProjectID"].nunique().mean()
        c4.metric("Avg Projects / Employee", f"{avg_projects:.1f}")
        col1, col2 = st.columns(2)
        with col1:
            pc = projects_filtered["ProjectName"].value_counts().reset_index(); pc.columns=["ProjectName","Assignments"]
            fig = px.bar(pc, x="Assignments", y="ProjectName", orientation="h", title="Project Participation")
            st.plotly_chart(fig, use_container_width=True)
        with col2:
            fig = px.pie(projects_filtered, names="Role", hole=0.45, title="Project Roles")
            st.plotly_chart(fig, use_container_width=True)

# =========================================================
# ASSETS
# =========================================================
with tab_assets:
    st.subheader("💻 Asset Analytics")
    employee_assets_filtered = employee_assets_df[employee_assets_df["EmployeeID"].isin(filtered_df["EmployeeID"])]
    asset_details = employee_assets_filtered.merge(assets_df, on="AssetID", how="left").merge(df[["EmployeeID","FullName","Department"]], on="EmployeeID", how="left")
    if asset_details.empty:
        st.warning("No asset records match the selected filters.")
    else:
        c1, c2, c3, c4 = st.columns(4)
        c1.metric("Assigned Assets", f"{len(asset_details):,}")
        c2.metric("Active Assignments", f"{asset_details['ReturnedDate'].isna().sum():,}")
        c3.metric("Returned", f"{asset_details['ReturnedDate'].notna().sum():,}")
        c4.metric("Asset Types", f"{asset_details['AssetName'].nunique():,}")
        col1, col2 = st.columns(2)
        with col1:
            ac = asset_details["AssetName"].value_counts().reset_index(); ac.columns=["AssetName","Assets"]
            fig = px.bar(ac, x="Assets", y="AssetName", orientation="h", title="Assigned Assets by Type")
            st.plotly_chart(fig, use_container_width=True)
        with col2:
            fig = px.pie(asset_details, names="AssetStatus", hole=0.45, title="Assigned Asset Status")
            st.plotly_chart(fig, use_container_width=True)
        st.dataframe(asset_details[["EmployeeID","FullName","Department","AssetID","AssetName","SerialNumber","AssetStatus","AssignedDate","ReturnedDate"]], use_container_width=True, hide_index=True)

# =========================================================
# PERFORMANCE
# =========================================================

with tab_performance:

    st.subheader("⭐ Performance Analytics")

    performance_filtered = performance_df[
        performance_df["EmployeeID"].isin(
            filtered_df["EmployeeID"]
        )
    ]

    if performance_filtered.empty:

        st.warning(
            "No performance records match the filters."
        )

    else:

        avg_kpi = (
            performance_filtered[
                "KPI"
            ].mean()
        )

        avg_rating = (
            performance_filtered[
                "Rating"
            ].mean()
        )

        highest_kpi = (
            performance_filtered[
                "KPI"
            ].max()
        )

        reviews = len(
            performance_filtered
        )

        c1, c2, c3, c4 = st.columns(4)

        c1.metric(
            "Average KPI",
            f"{avg_kpi:.1f}"
        )

        c2.metric(
            "Average Rating",
            f"{avg_rating:.2f} / 5"
        )

        c3.metric(
            "Highest KPI",
            f"{highest_kpi:.0f}"
        )

        c4.metric(
            "Performance Reviews",
            f"{reviews:,}"
        )

        employee_performance = (
            performance_filtered
            .groupby("EmployeeID")
            .agg(
                KPI=("KPI", "mean"),
                Rating=("Rating", "mean")
            )
            .reset_index()
        )

        employee_performance = (
            employee_performance
            .merge(
                df[
                    [
                        "EmployeeID",
                        "FullName",
                        "Department",
                        "JobTitle"
                    ]
                ],
                on="EmployeeID"
            )
        )

        col1, col2 = st.columns(2)

        with col1:

            top_kpi = (
                employee_performance
                .sort_values(
                    "KPI",
                    ascending=False
                )
                .head(10)
            )

            fig = px.bar(

                top_kpi,

                x="KPI",

                y="FullName",

                orientation="h",

                title="Top 10 Employees by KPI",

                hover_data=[
                    "Department",
                    "JobTitle"
                ]
            )

            st.plotly_chart(
                fig,
                use_container_width=True
            )

        with col2:

            fig = px.scatter(

                employee_performance,

                x="KPI",

                y="Rating",

                hover_name="FullName",

                color="Department",

                title="KPI vs Performance Rating"
            )

            st.plotly_chart(
                fig,
                use_container_width=True
            )

        st.subheader(
            "Employee Performance Details"
        )

        st.dataframe(

            employee_performance
            .sort_values(
                "KPI",
                ascending=False
            ),

            use_container_width=True,

            hide_index=True
        )
# =========================================================
# SALARY ANALYSIS
# =========================================================
with tab_salary:

    st.subheader("Salary Analytics")

    if not filtered_df.empty:

        c1, c2, c3, c4 = st.columns(4)

        c1.metric(
            "Minimum Salary",
            f"{filtered_df['BasicSalary'].min():,.0f} SAR"
        )

        c2.metric(
            "Maximum Salary",
            f"{filtered_df['BasicSalary'].max():,.0f} SAR"
        )

        c3.metric(
            "Average Salary",
            f"{filtered_df['BasicSalary'].mean():,.0f} SAR"
        )

        c4.metric(
            "Salary Cost",
            f"{filtered_df['BasicSalary'].sum():,.0f} SAR"
        )

        department_salary = (
            filtered_df
            .groupby("Department")
            .agg(
                Employees=("EmployeeID", "count"),
                AverageSalary=("BasicSalary", "mean"),
                MinimumSalary=("BasicSalary", "min"),
                MaximumSalary=("BasicSalary", "max"),
                TotalSalary=("BasicSalary", "sum")
            )
            .reset_index()
            .sort_values(
                "AverageSalary",
                ascending=False
            )
        )

        st.dataframe(
            department_salary,
            use_container_width=True,
            hide_index=True
        )

        fig = px.scatter(
            filtered_df,
            x="EmployeeID",
            y="BasicSalary",
            color="Department",
            hover_name="FullName",
            hover_data=[
                "JobTitle",
                "City"
            ],
            title="Employee Salary Analysis"
        )

        st.plotly_chart(
            fig,
            use_container_width=True
        )

# =========================================================
# SQL ANALYSIS
# =========================================================
with tab_sql:

    st.subheader("SQL Database Structure")

    tables = re.findall(
        r"CREATE\s+TABLE\s+([A-Za-z_][A-Za-z0-9_]*)",
        sql_text,
        re.IGNORECASE
    )

    views = re.findall(
        r"CREATE\s+VIEW\s+([A-Za-z_][A-Za-z0-9_]*)",
        sql_text,
        re.IGNORECASE
    )

    procedures = re.findall(
        r"CREATE\s+PROCEDURE\s+([A-Za-z_][A-Za-z0-9_]*)",
        sql_text,
        re.IGNORECASE
    )

    triggers = re.findall(
        r"CREATE\s+TRIGGER\s+([A-Za-z_][A-Za-z0-9_]*)",
        sql_text,
        re.IGNORECASE
    )

    c1, c2, c3, c4, c5 = st.columns(5)

    c1.metric(
        "Employees",
        employee_count
    )

    c2.metric(
        "Tables",
        len(tables)
    )

    c3.metric(
        "Views",
        len(views)
    )

    c4.metric(
        "Procedures",
        len(procedures)
    )

    c5.metric(
        "Triggers",
        len(triggers)
    )

    st.divider()

    col1, col2 = st.columns(2)

    with col1:

        st.write("### Tables")

        st.dataframe(
            pd.DataFrame({
                "Table Name": tables
            }),
            use_container_width=True,
            hide_index=True
        )

    with col2:

        st.write("### Views")

        st.dataframe(
            pd.DataFrame({
                "View Name": views
            }),
            use_container_width=True,
            hide_index=True
        )

    st.write("### Database Objects")

    objects = []

    for name in tables:
        objects.append({
            "Object Type": "Table",
            "Object Name": name
        })

    for name in views:
        objects.append({
            "Object Type": "View",
            "Object Name": name
        })

    for name in procedures:
        objects.append({
            "Object Type": "Stored Procedure",
            "Object Name": name
        })

    for name in triggers:
        objects.append({
            "Object Type": "Trigger",
            "Object Name": name
        })

    st.dataframe(
        pd.DataFrame(objects),
        use_container_width=True,
        hide_index=True
    )

    with st.expander("View SQL Source Code"):

        st.code(
            sql_text,
            language="sql"
        )

# =========================================================
# FOOTER
# =========================================================
st.divider()

st.caption(
    "Employees SQL Analytics • Python • Pandas • Streamlit • Plotly"
)
