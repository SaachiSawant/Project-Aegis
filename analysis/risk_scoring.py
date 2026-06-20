RISK_WEIGHTS = {
    "READ_SMS": 10,
    "SEND_SMS": 10,
    "RECEIVE_SMS": 10,
    "READ_CONTACTS": 7,
    "READ_PHONE_STATE": 8,
    "SYSTEM_ALERT_WINDOW": 9,
    "REQUEST_INSTALL_PACKAGES": 10,
    "RECORD_AUDIO": 8,
    "CAMERA": 6,
    "ACCESS_FINE_LOCATION": 4,
    "WRITE_EXTERNAL_STORAGE": 3,
    "INTERNET": 2
}

def calculate_risk(permissions):

    score = 0
    findings = []

    for permission in permissions:

        for key, weight in RISK_WEIGHTS.items():

            if key in permission:

                score += weight

                findings.append({
                    "permission": permission,
                    "weight": weight
                })

    score = min(score, 100)

    return {
        "score": score,
        "findings": findings
    }