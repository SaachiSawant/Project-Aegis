import os
import pandas as pd

from ml.create_dataset import extract_features


def build_dataset(apk_folder):

    apk_folder = os.path.abspath(apk_folder)

    data = []

    for apk in os.listdir(apk_folder):

        apk_path = os.path.join(apk_folder, apk)

        if not apk_path.endswith(".apk"):
            continue

        if not os.path.exists(apk_path):
            print(f"Skipping missing file: {apk_path}")
            continue

        try:
            features = extract_features(apk_path)
            features["label"] = 0
            data.append(features)

        except Exception as e:
            print(f"Skipping {apk}: {e}")

    return pd.DataFrame(data)