from pages.home_page import HomePage
from utils.data_loader import get_test_data


login_data = get_test_data(
    "data/login_data.xlsx",
    sheet_name="Login"
)

email_data = login_data[0]


def test_email_list(logged_in_page):

    home_page = HomePage(
        logged_in_page
    )

    home_page.click_home()

    home_page.click_email()

    assert home_page.create_email_list_button.is_visible(), (
        "Email page did not open"
    )

    print("Email Page Verified")

    home_page.create_email_list(
        email_data["Title"],
        email_data["Email"]
    )

    home_page.send_email(
        email_data["Email"],
        email_data["Content"]
    )
