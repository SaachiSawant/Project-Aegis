import os
import pandas as pd

from analysis.decompile import decompile_apk
from analysis.manifest_analyzer import extract_permissions
from analysis.risk_scoring import calculate_risk
from analysis.api_analyzer import scan_source_folder


def extract_features(apk_path):

    apk_path = os.path.abspath(apk_path)

    if not os.path.exists(apk_path):
        raise FileNotFoundError(f"APK not found: {apk_path}")

    output_dir = decompile_apk(apk_path)

    manifest = os.path.join(output_dir, "resources", "AndroidManifest.xml")
    source = os.path.join(output_dir, "sources")

    if not os.path.exists(manifest):
        raise FileNotFoundError(f"Manifest missing: {manifest}")

    permissions = extract_permissions(manifest)
    risk = calculate_risk(permissions)
    apis = scan_source_folder(source)

    return {
        "num_permissions": len(permissions),
        "risk_score": risk["score"],
        "num_risky_permissions": len(risk["findings"]),
        "num_suspicious_apis": len(apis)
    }


def label_apk(features):

    # heuristic labeling (temporary training strategy)

    if features["risk_score"] >= 60:
        return 1  # malware
    elif features["risk_score"] >= 30:
        return 1  # suspicious treated as malware
    else:
        return 0  # benign


def build_dataset(apk_folder):

    data = []

    for apk in os.listdir(apk_folder):

        if not apk.endswith(".apk"):
            continue

        path = os.path.join(apk_folder, apk)

        try:
            features = extract_features(path)
            features["label"] = 0  # temporary default label
            data.append(features)

        except Exception as e:
            print(f"Skipping {apk}: {e}")

    df = pd.DataFrame(data)

    df.to_csv("ml/dataset.csv", index=False)

    return df