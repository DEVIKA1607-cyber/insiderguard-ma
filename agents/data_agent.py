
import pandas as pd
from pathlib import Path

# Agent 1: Data Collection Agent

def collect_data(uploaded_file=None):

    print("Data Collection Agent Started")

    # If a CSV file is uploaded, read that file
    if uploaded_file is not None:
        data = pd.read_csv(uploaded_file)

    else:
        # Otherwise, read the default employee CSV
        file_path = (
            Path(__file__).resolve().parent.parent
            / "data"
            / "employee_logs.csv"
        )

        data = pd.read_csv(file_path)

    # Required columns
    required_columns = [
        "user_id",
        "login_time",
        "files_accessed",
        "downloads",
        "usb_connected"
    ]

    # Check required columns
    if not all(column in data.columns for column in required_columns):
        raise ValueError("Required CSV columns are missing")

    # Check empty data
    if data.empty:
        raise ValueError("Employee data is empty")

    # Check missing values
    if data[required_columns].isnull().any().any():
        raise ValueError("Employee data contains missing values")

    print("Employee Data Collected Successfully!")

    return data
