from pages.app_management_page import ApplicationManagementPage
from utils.data_loader import get_test_data


login_data = get_test_data(
    "data/login_data.xlsx",
    sheet_name="Login"
)

create_input = login_data[0]
edit_input = login_data[1]


def open_edi_filter(page):

    app_management_page = ApplicationManagementPage(page)

    app_management_page.click_application_management()

    app_management_page.click_edi_filter()

    page.wait_for_timeout(3000)

    return app_management_page


def test_create_edi_filter(logged_in_page):

    app_management_page = open_edi_filter(
        logged_in_page
    )

    app_management_page.create_edi_filter(
        create_input
    )


def test_edit_edi_filter(logged_in_page):

    app_management_page = open_edi_filter(
        logged_in_page
    )

    app_management_page.click_edit_by_note(
        create_input["note"]
    )

    app_management_page.edit_edi_filter(
        edit_input
    )