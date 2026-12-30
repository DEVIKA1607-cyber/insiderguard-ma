
import pandas as pd

from sklearn.ensemble import IsolationForest

from sklearn.metrics import (
    accuracy_score,
    precision_score,
    recall_score,
    f1_score,
    confusion_matrix,
    classification_report
)

from pathlib import Path


# Locate project data folder
data_folder = Path(__file__).resolve().parent / "data"


# Read baseline and evaluation datasets
baseline = pd.read_csv(data_folder / "normal_baseline.csv")

test_data = pd.read_csv(data_folder / "evaluation_test.csv")


# Convert login time into numeric hours
baseline["login_hour"] = pd.to_datetime(
    baseline["login_time"],
    format="%H:%M"
).dt.hour

test_data["login_hour"] = pd.to_datetime(
    test_data["login_time"],
    format="%H:%M"
).dt.hour


# Select features
features = [
    "login_hour",
    "files_accessed",
    "downloads",
    "usb_connected"
]


# Train Isolation Forest
model = IsolationForest(
    contamination="auto",
    random_state=42
)

model.fit(baseline[features])


# Predict employee behaviour
predictions = model.predict(test_data[features])

test_data["predicted_status"] = pd.Series(
    predictions
).map({
    1: "Normal",
    -1: "Suspicious"
})


# Compare actual and predicted results
actual = test_data["actual_status"]
predicted = test_data["predicted_status"]


# Calculate evaluation metrics
print("\nMODEL EVALUATION RESULTS")

print("Accuracy:", accuracy_score(actual, predicted))

print(
    "Precision:",
    precision_score(
        actual,
        predicted,
        pos_label="Suspicious",
        zero_division=0
    )
)

print(
    "Recall:",
    recall_score(
        actual,
        predicted,
        pos_label="Suspicious",
        zero_division=0
    )
)

print(
    "F1 Score:",
    f1_score(
        actual,
        predicted,
        pos_label="Suspicious",
        zero_division=0
    )
)


# Display confusion matrix
print("\nCONFUSION MATRIX")

print(
    confusion_matrix(
        actual,
        predicted,
        labels=["Normal", "Suspicious"]
    )
)


# Display detailed report
print("\nCLASSIFICATION REPORT")

print(
    classification_report(
        actual,
        predicted,
        zero_division=0
    )
)


# Display individual predictions
print("\nINDIVIDUAL PREDICTIONS")

print(
    test_data[
        ["user_id", "actual_status", "predicted_status"]
    ].to_string(index=False)
)
