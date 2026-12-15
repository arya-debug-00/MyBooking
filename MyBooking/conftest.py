import os
import pytest
import allure

from pathlib import Path
from playwright.sync_api import sync_playwright

from pages.login_page import LoginPage
from utils.data_loader import get_test_data


# =====================================================
# XML TEST EXECUTION ORDER
# =====================================================

def pytest_collection_modifyitems(session, config, items):

    xml_order = os.environ.get("MYBOOKING_TEST_ORDER")

    if xml_order:

        ordered_files = [
            str(Path(path).resolve())
            for path in xml_order.split(os.pathsep)
        ]

        order_map = {
            path: index
            for index, path in enumerate(ordered_files)
        }

        items.sort(
            key=lambda item: (
                order_map.get(
                    str(item.path.resolve()),
                    len(order_map)
                ),
                item.nodeid
            )
        )

    else:

        # Default execution order
        items.sort(
            key=lambda item: (
                item.path.name.lower(),
                item.name
            )
        )

    print("\n========== TEST EXECUTION ORDER ==========")

    for index, item in enumerate(items, start=1):
        print(f"{index:02d}. {item.nodeid}")

    print("==========================================\n")


# =====================================================
# PLAYWRIGHT LOGIN FIXTURE
# =====================================================

@pytest.fixture(scope="session")
def logged_in_page():

    print("===== LOGIN FIXTURE STARTED =====")

    data = get_test_data(
        "data/login_data.xlsx",
        sheet_name="Login"
    )

    test_input = data[0]

    with sync_playwright() as p:

        browser = p.chromium.launch(
            headless=False,
            args=["--start-maximized"]
        )

        context = browser.new_context(
            no_viewport=True
        )

        page = context.new_page()

        login_page = LoginPage(page)

        login_page.navigate()

        login_page.login(
            test_input["username"],
            test_input["password"]
        )

        page.wait_for_timeout(40000)

        page.get_by_role(
            "button",
            name="Verify",
            exact=True
        ).click()

        print("===== LOGIN SUCCESSFUL =====")

        page.wait_for_timeout(45000)

        yield page

        context.close()
        browser.close()


# =====================================================
# ALLURE SCREENSHOT ON TEST FAILURE
# =====================================================

@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item, call):

    outcome = yield

    report = outcome.get_result()

    if report.when == "call" and report.failed:

        page = item.funcargs.get("logged_in_page")

        if page is not None:

            try:

                screenshot = page.screenshot(
                    full_page=True
                )

                allure.attach(
                    screenshot,
                    name=f"FAILED_{item.name}",
                    attachment_type=allure.attachment_type.PNG
                )

                print(
                    f"Allure screenshot captured: {item.name}"
                )

            except Exception as error:

                print(
                    f"Unable to capture screenshot: {error}"
                )