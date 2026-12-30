
# Agent 3: Risk Assessment Agent

def calculate_risk(data):

    print("Risk Assessment Agent Started")

    data = data.copy()

    risk_scores = []

    for index, employee in data.iterrows():

        score = 0

        # Check unusual login time
        hour = int(employee["login_time"].split(":")[0])

        if hour >= 20 or hour < 6:
            score += 20

        # Check number of files accessed
        if employee["files_accessed"] >= 50:
            score += 30

        # Check number of downloads
        if employee["downloads"] >= 20:
            score += 30

        # Check USB connection
        if employee["usb_connected"] == 1:
            score += 20

        risk_scores.append(min(score, 100))

    data["risk_score"] = risk_scores

    # Assign risk levels
    def get_risk_level(score):

        if score >= 70:
            return "High"

        elif score >= 30:
            return "Medium"

        else:
            return "Low"

    data["risk_level"] = data["risk_score"].apply(
        get_risk_level
    )

    print("Risk Assessment Completed!")

    return data
