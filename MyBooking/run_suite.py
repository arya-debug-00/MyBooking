import argparse
import os
import subprocess
import sys
import xml.etree.ElementTree as ET

from pathlib import Path


# Project paths
BASE_DIR = Path(__file__).resolve().parent

TEST_DIR = BASE_DIR / "tests"
SUITE_DIR = BASE_DIR / "suites"
REPORT_DIR = BASE_DIR / "reports"


# Available suites
SUITES = {
    "sanity": "sanity.xml",
    "regression": "regression.xml",
    "full": "fullSuite.xml",
}


def run_suite(suite_name, collect_only=False):

    # Find XML suite
    suite_file = SUITE_DIR / SUITES[suite_name]

    if not suite_file.is_file():
        print(f"Suite not found: {suite_file}")
        return 1

    # Read XML
    tree = ET.parse(suite_file)
    root = tree.getroot()

    test_files = []

    for test in root.findall("test"):

        filename = test.get("file")

        if not filename:
            print("Missing file attribute in XML")
            return 1

        test_path = TEST_DIR / filename

        if not test_path.is_file():
            print(f"Test file not found: {test_path}")
            return 1

        if test_path in test_files:
            print(f"Duplicate test file: {filename}")
            return 1

        test_files.append(test_path)

    if not test_files:
        print("No tests configured in XML")
        return 1

    # Create report folders
    html_dir = REPORT_DIR / "html"
    allure_dir = REPORT_DIR / "allure-results" / suite_name

    html_dir.mkdir(parents=True, exist_ok=True)
    allure_dir.mkdir(parents=True, exist_ok=True)

    # Display requested order
    print("\n========== MYBOOKING EXECUTION ORDER ==========")

    for index, file in enumerate(test_files, start=1):
        print(f"{index:02d}. {file.name}")

    print("===============================================\n")

    # Pass the XML order to pytest
    environment = os.environ.copy()

    environment["MYBOOKING_TEST_ORDER"] = os.pathsep.join(
        str(file.resolve()) for file in test_files
    )

    # Build pytest command
    command = [
        sys.executable,
        "-m",
        "pytest",
        *[str(file) for file in test_files],
        "-v",
        "-s",
        "-x",
         "-o",
        "addopts=",
        f"--html={html_dir / (suite_name + '_report.html')}",
        "--self-contained-html",
        f"--alluredir={allure_dir}",
        "--clean-alluredir",
    ]

    if collect_only:
        command.append("--collect-only")

    # Run all tests in one pytest session
    return subprocess.call(
        command,
        cwd=BASE_DIR,
        env=environment
    )


if __name__ == "__main__":

    parser = argparse.ArgumentParser()

    parser.add_argument(
        "--suite",
        required=True,
        choices=["sanity", "regression", "full"]
    )

    parser.add_argument(
    "--collect-only",
    action="store_true",
    help="Verify test execution order without running tests"
    )



    args = parser.parse_args()

    sys.exit(
        run_suite(
            args.suite,
            collect_only=args.collect_only
        )
    )
