
import streamlit as st
import pandas as pd
import plotly.express as px
st.set_page_config(
    page_title="InsiderGuard AI",
    page_icon="🔐",
    layout="wide"
)

from pathlib import Path

# Load professional CSS theme
css_path = Path(__file__).parent / "style.css"

with open(css_path, "r", encoding="utf-8") as file:
    st.markdown(
        f"<style>{file.read()}</style>",
        unsafe_allow_html=True
    )
from sklearn.ensemble import IsolationForest


from sklearn.metrics import (
    accuracy_score,
    precision_score,
    recall_score,
    f1_score,
    confusion_matrix,
    classification_report
)

from agents.data_agent import collect_data
from agents.behaviour_agent import analyze_behavior
from agents.risk_agent import calculate_risk
from agents.prevention_agent import prevent_data_leakage






# Professional Website Sidebar

with st.sidebar:

    st.title("🔐 InsiderGuard AI")

    st.caption("INSIDER THREAT MONITORING")

    st.divider()

    st.subheader("Navigation")

    page = st.radio(
        "Select Page",
        [
            "🏠 Dashboard",
            "👥 Employee Monitoring",
            "🚨 Security Alerts",
            "📊 Model Evaluation",
            "📁 Reports"
        ]
    )

    st.divider()

    st.caption("AI-Powered Security Platform")

    st.caption("Version 1.0")


# Main Page Heading

if page == "🏠 Dashboard":
    st.title("🏠 Security Dashboard")

elif page == "👥 Employee Monitoring":
    st.title("👥 Employee Monitoring")

elif page == "🚨 Security Alerts":
    st.title("🚨 Security Alerts")

elif page == "📊 Model Evaluation":
    st.title("📊 Model Evaluation")

elif page == "📁 Reports":
    st.title("📁 Security Reports")

st.caption("InsiderGuard AI | AI-Powered Insider Threat Monitoring")


st.write(
    "Multi-Agent AI-Based Detection and Prevention "
    "of Insider Data Leakage through Abnormal User Behavior"
)

st.divider()

if page == "🏠 Dashboard":

    st.title("🏠 Security Dashboard")

    # CSV Upload Section
    st.subheader("📁 Upload Employee Activity Dataset")

    uploaded_file = st.file_uploader(
        "Choose an employee CSV file",
        type=["csv"]
    )


    if uploaded_file is not None:

        try:
            data = collect_data(uploaded_file)

            required_columns = [
                "user_id",
                "login_time",
                "files_accessed",
                "downloads",
                "usb_connected"
            ]

            if not all(column in data.columns for column in required_columns):
                st.error("Invalid CSV! Required columns are missing.")

            elif data.empty:
                st.error("The uploaded CSV is empty.")

            elif data[required_columns].isnull().any().any():
                st.error("CSV contains missing values. Please correct them.")

            else:
                st.success("Employee dataset uploaded successfully!")

                # Run Agent 2
                data = analyze_behavior(data)

                # Run Agent 3
                data = calculate_risk(data)

                # Run Agent 4
                data = prevent_data_leakage(data)
                st.session_state["analysis_data"] = data

                st.divider()

                # Dashboard Metrics
                st.subheader("📊 Security Overview")

                col1, col2, col3 = st.columns(3)

                col1.metric("Total Employees", len(data))

                col2.metric(
                    "Suspicious Activities",
                    len(data[data["status"] == "Suspicious"])
                )

                col3.metric(
                    "High Risk Users",
                    len(data[data["risk_level"] == "High"])
                )

                st.divider()

                # Employee Search and Filter
                st.subheader("👥 Employee Activity Analysis")

                st.write("Search employees and filter them by risk level.")

                search_user = st.text_input(
                    "🔍 Search Employee ID",
                    placeholder="Example: EMP002"
                )

                risk_filter = st.selectbox(
                    "Filter by Risk Level",
                    ["All", "Low", "Medium", "High"]
                )

                filtered_data = data.copy()

                if search_user:
                    filtered_data = filtered_data[
                        filtered_data["user_id"].astype(str).str.contains(
                            search_user,
                            case=False,
                            na=False
                        )
                    ]

                if risk_filter != "All":
                    filtered_data = filtered_data[
                        filtered_data["risk_level"] == risk_filter
                    ]

                st.dataframe(
                    filtered_data,
                    width="stretch"
                )

                st.write("Employees displayed:", len(filtered_data))

                # Risk Chart
                st.subheader("📈 Employee Risk Scores")

                fig = px.bar(
                    data,
                    x="user_id",
                    y="risk_score",
                    color="risk_level",
                    title="Employee Risk Score Analysis"
                )

                st.plotly_chart(fig, width="stretch")

                # Risk Distribution Chart
                st.subheader("🥧 Risk Level Distribution")

                risk_counts = data["risk_level"].value_counts().reset_index()

                risk_counts.columns = ["Risk Level", "Employee Count"]

                pie_chart = px.pie(
                    risk_counts,
                    names="Risk Level",
                    values="Employee Count",
                    title="Distribution of Employee Risk Levels",
                    hole=0.4
                )

                st.plotly_chart(
                    pie_chart,
                    width="stretch"
                )


                
                # AI Security Insights
                st.divider()

                st.subheader("🧠 AI Security Insights")

                high_risk_count = len(
                    data[data["risk_level"] == "High"]
                )

                medium_risk_count = len(
                    data[data["risk_level"] == "Medium"]
                )

                low_risk_count = len(
                    data[data["risk_level"] == "Low"]
                )

                suspicious_count = len(
                    data[data["status"] == "Suspicious"]
                )

                insight_col1, insight_col2 = st.columns(2)

                with insight_col1:
                    st.info(
                        f"🔍 {suspicious_count} employees were flagged "
                        "as suspicious by the behaviour detection model."
                    )

                    st.warning(
                        f"🚨 {high_risk_count} employees have High Risk "
                        "and require administrator review."
                    )

                with insight_col2:
                    st.info(
                        f"📊 {medium_risk_count} employees have Medium Risk."
                    )

                    st.success(
                        f"✅ {low_risk_count} employees have Low Risk."
                    )

                st.caption(
                    "Insights generated from the current employee analysis."
                )

                st.divider()

                # Security Alerts
                st.subheader("🚨 Security Alerts")

                alerts = data[data["risk_level"] != "Low"]

                if not alerts.empty:

                    for _, employee in alerts.iterrows():

                        st.warning(
                            f"{employee['user_id']}: "
                            f"{employee['security_alert']} - "
                            f"{employee['recommended_action']}"
                        )

                else:
                    st.success("No high-risk activities detected.")

                st.divider()

                # Model Evaluation Section
                st.subheader("🎯 Model Evaluation")

                if "actual_status" in data.columns:

                    actual = data["actual_status"]
                    predicted = data["status"]

                    valid_labels = ["Normal", "Suspicious"]

                    if not actual.isin(valid_labels).all():

                        st.error(
                            "Actual status must contain only "
                            "'Normal' or 'Suspicious'."
                        )

                    else:

                        accuracy = accuracy_score(actual, predicted)

                        precision = precision_score(
                            actual,
                            predicted,
                            pos_label="Suspicious",
                            zero_division=0
                        )

                        recall = recall_score(
                            actual,
                            predicted,
                            pos_label="Suspicious",
                            zero_division=0
                        )

                        f1 = f1_score(
                            actual,
                            predicted,
                            pos_label="Suspicious",
                            zero_division=0
                        )

                        st.info(
                            "Evaluation uses the actual_status labels "
                            "provided in the uploaded test dataset."
                        )

                        col1, col2, col3, col4 = st.columns(4)

                        col1.metric("Accuracy", f"{accuracy * 100:.2f}%")
                        col2.metric("Precision", f"{precision * 100:.2f}%")
                        col3.metric("Recall", f"{recall * 100:.2f}%")
                        col4.metric("F1 Score", f"{f1 * 100:.2f}%")

                        # Confusion Matrix
                        st.subheader("📊 Confusion Matrix")

                        matrix = confusion_matrix(
                            actual,
                            predicted,
                            labels=["Normal", "Suspicious"]
                        )

                        matrix_df = pd.DataFrame(
                            matrix,
                            index=["Actual Normal", "Actual Suspicious"],
                            columns=["Predicted Normal", "Predicted Suspicious"]
                        )

                        confusion_chart = px.imshow(
                            matrix_df,
                            text_auto=True,
                            title="Actual vs Predicted Behaviour",
                            labels={
                                "x": "Predicted Status",
                                "y": "Actual Status",
                                "color": "Count"
                            }
                        )

                        st.plotly_chart(
                            confusion_chart,
                            width="stretch"
                        )

                        # Classification Report
                        st.subheader("📋 Classification Report")

                        report = classification_report(
                            actual,
                            predicted,
                            labels=["Normal", "Suspicious"],
                            output_dict=True,
                            zero_division=0
                        )

                        report_df = pd.DataFrame(report).transpose()

                        st.dataframe(
                            report_df,
                            width="stretch"
                        )

                        # Individual Predictions
                        st.subheader("🔍 Actual vs Predicted Results")

                        evaluation_results = data[
                            ["user_id", "actual_status", "status"]
                        ].rename(
                            columns={"status": "predicted_status"}
                        )

                        st.dataframe(
                            evaluation_results,
                            width="stretch"
                        )

                        st.caption(
                            "Note: Evaluation labels are simulated and "
                            "manually assigned for this academic prototype. "
                            "These results do not establish real-world accuracy."
                        )

                else:

                    st.info(
                        "Upload evaluation_test.csv containing the "
                        "actual_status column to view model evaluation results."
                    )

                st.divider()

                # Download Results
                csv_data = data.to_csv(index=False).encode("utf-8")

                st.download_button(
                    label="⬇️ Download Analysis Report",
                    data=csv_data,
                    file_name="employee_security_report.csv",
                    mime="text/csv"
                )

        except Exception as error:

            st.error(f"Unable to analyse the uploaded file: {error}")

    else:

        st.info("Please upload an employee CSV file to begin analysis.")


elif page == "👥 Employee Monitoring":

    st.subheader("👥 Employee Activity Monitoring")

    st.write(
        "Monitor employee activities, access patterns "
        "and individual security risk levels."
    )

    if "analysis_data" in st.session_state:

        employee_data = st.session_state["analysis_data"]

        st.subheader("🔍 Search Employee")

        search_user = st.text_input(
            "Enter Employee ID",
            placeholder="Example: EMP002",
            key="monitor_search"
        )

        risk_filter = st.selectbox(
            "Filter by Risk Level",
            ["All", "Low", "Medium", "High"],
            key="monitor_risk"
        )

        filtered_employees = employee_data.copy()

        if search_user:
            filtered_employees = filtered_employees[
                filtered_employees["user_id"].astype(str).str.contains(
                    search_user,
                    case=False,
                    na=False
                )
            ]

        if risk_filter != "All":
            filtered_employees = filtered_employees[
                filtered_employees["risk_level"] == risk_filter
            ]

        st.subheader("📋 Employee Records")

        st.dataframe(
            filtered_employees,
            width="stretch"
        )

        st.write(
            "Employees displayed:",
            len(filtered_employees)
        )

    else:

        st.warning(
            "No employee data available. "
            "Please upload employee_logs.csv from the Dashboard first."
        )

elif page == "🚨 Security Alerts":

    st.subheader("🚨 Security Alert Centre")

    st.write(
        "Monitor suspicious employee activities "
        "and review recommended security actions."
    )

    if "analysis_data" in st.session_state:

        alert_data = st.session_state["analysis_data"]

        alerts = alert_data[
            alert_data["risk_level"] != "Low"
        ]

        high_risk = len(
            alerts[alerts["risk_level"] == "High"]
        )

        medium_risk = len(
            alerts[alerts["risk_level"] == "Medium"]
        )

        col1, col2, col3 = st.columns(3)

        col1.metric("Total Alerts", len(alerts))
        col2.metric("High Risk Alerts", high_risk)
        col3.metric("Medium Risk Alerts", medium_risk)

        st.divider()

        if alerts.empty:

            st.success("No security alerts detected!")

        else:

            st.subheader("⚠️ Detected Security Incidents")

            for _, employee in alerts.iterrows():

                st.warning(
                    f"Employee: {employee['user_id']} | "
                    f"Risk: {employee['risk_level']} | "
                    f"Score: {employee['risk_score']}/100"
                )

                st.write(
                    "**Alert:**",
                    employee["security_alert"]
                )

                st.write(
                    "**Recommended Action:**",
                    employee["recommended_action"]
                )

                st.divider()

    else:

        st.info(
            "Please upload employee data from the Dashboard first."
        )

elif page == "📊 Model Evaluation":

    st.subheader("📊 AI Model Performance")

    st.write(
        "Evaluate the Isolation Forest model "
        "using simulated employee activity data."
    )

    # Load evaluation datasets
    data_folder = Path(__file__).parent / "data"

    baseline = pd.read_csv(
        data_folder / "normal_baseline.csv"
    )

    test_data = pd.read_csv(
        data_folder / "evaluation_test.csv"
    )

    # Convert login time into numeric hours
    baseline["login_hour"] = pd.to_datetime(
        baseline["login_time"],
        format="%H:%M"
    ).dt.hour

    test_data["login_hour"] = pd.to_datetime(
        test_data["login_time"],
        format="%H:%M"
    ).dt.hour

    # Select model features
    features = [
        "login_hour",
        "files_accessed",
        "downloads",
        "usb_connected"
    ]

    # Train the model
    model = IsolationForest(
        contamination="auto",
        random_state=42
    )

    model.fit(baseline[features])

    # Predict employee behaviour
    predictions = model.predict(test_data[features])

    test_data["predicted_status"] = pd.Series(
        predictions,
        index=test_data.index
    ).map({
        1: "Normal",
        -1: "Suspicious"
    })

    actual = test_data["actual_status"]
    predicted = test_data["predicted_status"]

    # Calculate evaluation metrics
    accuracy = accuracy_score(actual, predicted)

    precision = precision_score(
        actual,
        predicted,
        pos_label="Suspicious",
        zero_division=0
    )

    recall = recall_score(
        actual,
        predicted,
        pos_label="Suspicious",
        zero_division=0
    )

    f1 = f1_score(
        actual,
        predicted,
        pos_label="Suspicious",
        zero_division=0
    )

    # Display performance metrics
    st.divider()
    st.subheader("🎯 Performance Metrics")

    col1, col2, col3, col4 = st.columns(4)

    col1.metric("Accuracy", f"{accuracy * 100:.2f}%")
    col2.metric("Precision", f"{precision * 100:.2f}%")
    col3.metric("Recall", f"{recall * 100:.2f}%")
    col4.metric("F1 Score", f"{f1 * 100:.2f}%")

    st.divider()

    # Confusion Matrix
    st.subheader("📈 Confusion Matrix")

    matrix = confusion_matrix(
        actual,
        predicted,
        labels=["Normal", "Suspicious"]
    )

    matrix_df = pd.DataFrame(
        matrix,
        index=["Actual Normal", "Actual Suspicious"],
        columns=["Predicted Normal", "Predicted Suspicious"]
    )

    st.dataframe(matrix_df, width="stretch")

    st.divider()

    # Classification Report
    st.subheader("📋 Classification Report")

    report = classification_report(
        actual,
        predicted,
        output_dict=True,
        zero_division=0
    )

    report_df = pd.DataFrame(report).transpose()

    st.dataframe(report_df, width="stretch")

    st.divider()

    # Individual Predictions
    st.subheader("👥 Actual vs Predicted Behaviour")

    st.dataframe(
        test_data[
            ["user_id", "actual_status", "predicted_status"]
        ],
        width="stretch"
    )

    st.caption(
        "Evaluation based on 10 simulated test records. "
        "Results are for academic demonstration only."
    )

elif page == "📁 Reports":

    st.subheader("📁 Employee Security Reports")

    st.write(
        "Generate and download employee activity "
        "and security risk reports."
    )

    if "analysis_data" in st.session_state:

        report_data = st.session_state["analysis_data"].copy()

        # Summary metrics
        total_employees = len(report_data)

        employees_with_alerts = len(
    report_data[
        report_data["risk_level"] != "Low"
    ]
)

        high_risk = len(
            report_data[
                report_data["risk_level"] == "High"
            ]
        )

        medium_risk = len(
            report_data[
                report_data["risk_level"] == "Medium"
            ]
        )

        low_risk = len(
            report_data[
                report_data["risk_level"] == "Low"
            ]
        )

        st.divider()

        st.subheader("📊 Security Overview")

        col1, col2, col3, col4 = st.columns(4)

        col1.metric("Total Employees", total_employees)
        col2.metric("Employees with Alerts", employees_with_alerts)
        col3.metric("High Risk", high_risk)
        col4.metric("Medium Risk", medium_risk)

        st.metric("Low Risk Employees", low_risk)

        st.divider()

        # Employee report
        st.subheader("📋 Detailed Employee Report")

        st.dataframe(
            report_data,
            width="stretch"
        )

        # Download report
        st.subheader("⬇️ Download Security Report")

        csv_report = report_data.to_csv(index=False).encode("utf-8")

        st.download_button(
            label="📥 Download CSV Report",
            data=csv_report,
            file_name="InsiderGuard_Security_Report.csv",
            mime="text/csv"
        )

    else:

        st.info(
            "Please upload employee data from the Dashboard first."
        )

st.caption("Academic prototype | Simulated employee activity data")
