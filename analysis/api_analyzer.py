import os

SUSPICIOUS_APIS = [

    "SmsManager",
    "TelephonyManager",

    "Runtime.getRuntime",

    "ProcessBuilder",

    "AccessibilityService",

    "DexClassLoader",

    "HttpURLConnection",

    "OkHttpClient"
]

def scan_source_folder(source_dir):

    findings = []

    for root, dirs, files in os.walk(source_dir):

        for file in files:

            if file.endswith(".java"):

                path = os.path.join(root, file)

                try:

                    with open(
                        path,
                        "r",
                        encoding="utf-8",
                        errors="ignore"
                    ) as f:

                        content = f.read()

                        for api in SUSPICIOUS_APIS:

                            if api in content:

                                findings.append({
                                    "api": api,
                                    "file": path
                                })

                except:
                    pass

    return findings