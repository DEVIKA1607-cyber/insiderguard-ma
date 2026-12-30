
import pandas as pd
from pathlib import Path
from sklearn.ensemble import IsolationForest

# Agent 2: Behaviour Analysis Agent

def analyze_behavior(data):

    print("Behaviour Analysis Agent Started")

    # Copy uploaded employee data
    data = data.copy()

    # Locate the normal baseline dataset
    file_path = (
        Path(__file__).resolve().parent.parent
        / "data"
        / "normal_baseline.csv"
    )

    # Read normal employee activity
    baseline = pd.read_csv(file_path)

    # Convert login time into numeric hours
    baseline["login_hour"] = pd.to_datetime(
        baseline["login_time"],
        format="%H:%M"
    ).dt.hour

    data["login_hour"] = pd.to_datetime(
        data["login_time"],
        format="%H:%M"
    ).dt.hour

    # Select activity features
    features = [
        "login_hour",
        "files_accessed",
        "downloads",
        "usb_connected"
    ]

    # Train using normal baseline data
    model = IsolationForest(
        contamination="auto",
        random_state=42
    )

    model.fit(baseline[features])

    # Analyse uploaded employee activities
    data["anomaly"] = model.predict(data[features])

    # Classify employee behaviour
    data["status"] = data["anomaly"].map({
        1: "Normal",
        -1: "Suspicious"
    })

    print("Behaviour Analysis Completed!")

    return data
