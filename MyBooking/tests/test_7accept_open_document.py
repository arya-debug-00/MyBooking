from pages.overview_today_page import OverviewTodayPage
from utils.data_loader import get_test_data


register_data = get_test_data(
    "data/login_data.xlsx",
    sheet_name="RegisterOrder"
)

order_data = register_data[1]


def test_accept_open_document(logged_in_page):

    overview_page = OverviewTodayPage(
        logged_in_page
    )

    overview_page.create_register(
        order_data["CustomerNumber"]
    )

    overview_page.fill_register_order(
        order_data
    )

    overview_page.select_order_type(
        order_data["OrderType"]
    )

    overview_page.create_order()

    overview_page.accept_and_open_document()