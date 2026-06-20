import os
import shutil
import subprocess
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parents[1]
JADX = REPO_ROOT / "tools" / "jadx" / "jadx-1.5.5" / "lib" / "jadx-1.5.5-all.jar"


def _resolve_java_executable():

    java_exe = shutil.which("java") or shutil.which("java.exe")

    if java_exe:
        return java_exe

    known_java = Path(r"C:\Program Files\Eclipse Adoptium\jdk-25.0.3.9-hotspot\bin\java.exe")
    if known_java.is_file():
        return str(known_java)

    java_home = os.environ.get("JAVA_HOME")
    if java_home:
        candidate = Path(java_home) / "bin" / "java.exe"
        if candidate.is_file():
            return str(candidate)

    raise FileNotFoundError(
        "Java executable not found. Install Java or add it to PATH / JAVA_HOME."
    )


def decompile_apk(apk_path):

    apk_path = os.path.abspath(apk_path)

    apk_name = os.path.splitext(os.path.basename(apk_path))[0]

    output_dir = REPO_ROOT / "reports" / "decompiled" / apk_name

    output_dir.mkdir(parents=True, exist_ok=True)

    if not os.path.isfile(apk_path):
        raise FileNotFoundError(f"APK not found: {apk_path}")

    if not JADX.is_file():
        raise FileNotFoundError(f"JADX jar not found: {JADX}")

    java_exe = _resolve_java_executable()

    cmd = [
        java_exe,
        "--enable-native-access=ALL-UNNAMED",
        "-cp",
        str(JADX),
        "jadx.cli.JadxCLI",
        apk_path,
        "--output-dir-src",
        str(output_dir / "sources"),
        "--output-dir-res",
        str(output_dir / "resources"),
        "--deobf",
        "--show-bad-code",
        "--no-imports"
    ]

    result = subprocess.run(
        cmd,
        cwd=str(REPO_ROOT),
        capture_output=True,
        text=True
    )

    if result.returncode != 0:
        raise RuntimeError(
            result.stderr or result.stdout or "JADX decompilation failed"
        )

    return str(output_dir)