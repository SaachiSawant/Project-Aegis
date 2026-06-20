import os

from analysis.decompile import decompile_apk
from analysis.manifest_analyzer import extract_permissions
from analysis.api_analyzer import scan_source_folder
from analysis.risk_scoring import calculate_risk


def get_risk_level(score):

    if score < 20:
        return "LOW"

    elif score < 50:
        return "MEDIUM"

    elif score < 80:
        return "HIGH"

    return "CRITICAL"


def analyze_apk(apk_path):

    output_dir = decompile_apk(apk_path)

    manifest_path = os.path.join(
        output_dir,
        "resources",
        "AndroidManifest.xml"
    )

    source_path = os.path.join(
        output_dir,
        "sources"
    )

    permissions = extract_permissions(
        manifest_path
    )

    risk_data = calculate_risk(
        permissions
    )

    api_findings = scan_source_folder(
        source_path
    )

    return {
        "apk_name": os.path.basename(apk_path),
        "permissions": permissions,
        "risk_score": risk_data["score"],
        "risk_level": get_risk_level(
            risk_data["score"]
        ),
        "permission_findings": risk_data["findings"],
        "suspicious_apis": api_findings
    }