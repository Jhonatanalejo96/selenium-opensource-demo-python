from datetime import datetime
from pathlib import Path
import subprocess
import sys


def main():
    root = Path(__file__).resolve().parents[1]
    reports_dir = root / "reports"
    reports_dir.mkdir(parents=True, exist_ok=True)

    # Elimina el reporte anterior antes de generar uno nuevo
    for old in reports_dir.glob("report_*.html"):
        old.unlink()
        print(f"Deleted previous report: {old.name}")

    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    report_file = reports_dir / f"report_{timestamp}.html"

    cmd = [
        sys.executable,
        "-m",
        "pytest",
        "tests/test_orangehrm_e2e.py",
        "-v",
        "-s",
        f"--rootdir={root}",
        f"--html={report_file}",
        "--self-contained-html",
    ]

    print(f"Generating report at: {report_file}")
    result = subprocess.run(cmd, cwd=root)

    if result.returncode == 0:
        print(f"Report created successfully: {report_file}")
    else:
        print("Report generation failed.")

    return result.returncode


if __name__ == "__main__":
    raise SystemExit(main())
