import json


# Sample banking control exception
control = {
    "control_id": "CTRL-001",
    "control_name": "Monthly Privileged User Access Review",
    "control_frequency": "Monthly",
    "exception": "Monthly access review was not completed",
    "days_overdue": 30,
    "evidence_available": False,
    "control_owner": "IT Security Team",
}


def analyse_control(control):
    risk_score = 0
    recommendations = []

    if control["days_overdue"] > 15:
        risk_score += 40
        recommendations.append("Complete the overdue access review immediately.")

    if not control["evidence_available"]:
        risk_score += 30
        recommendations.append("Collect and attach access review evidence.")

    if control["control_frequency"] == "Monthly":
        risk_score += 30

    if risk_score >= 70:
        risk_level = "HIGH"
    elif risk_score >= 40:
        risk_level = "MEDIUM"
    else:
        risk_level = "LOW"

    return {
        "control_id": control["control_id"],
        "control_name": control["control_name"],
        "exception": control["exception"],
        "risk_score": risk_score,
        "risk_level": risk_level,
        "recommendations": recommendations,
        "closure_status": "OPEN - Retesting required",
    }


analysis_result = analyse_control(control)

print("\n===== GRC CONTROL EXCEPTION ANALYSIS =====")
print(json.dumps(analysis_result, indent=4))
