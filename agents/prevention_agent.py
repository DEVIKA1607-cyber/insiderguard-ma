
# Agent 4: Prevention Agent

def prevent_data_leakage(data):

    print("Prevention Agent Started")

    data = data.copy()

    alerts = []
    recommended_actions = []

    for index, employee in data.iterrows():

        if employee["risk_level"] == "High":

            alerts.append("HIGH RISK ALERT")

            recommended_actions.append(
                "Recommend temporary access restriction "
                "and administrator investigation"
            )

        elif employee["risk_level"] == "Medium":

            alerts.append("MEDIUM RISK ALERT")

            recommended_actions.append(
                "Request additional verification"
            )

        else:

            alerts.append("NORMAL ACTIVITY")

            recommended_actions.append(
                "Continue regular monitoring"
            )

    data["security_alert"] = alerts

    data["recommended_action"] = recommended_actions

    print("Prevention Analysis Completed!")

    return data
