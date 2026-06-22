def get_risk_level(score):

    if score <= 30:
        return "LOW"

    elif score <= 60:
        return "MODERATE"

    elif score <= 80:
        return "HIGH"
    else:
        return "CRITICAL"
