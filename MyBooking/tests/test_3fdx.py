from pages.overview_today_page import OverviewTodayPage
from utils.data_loader import get_test_data


register_data = get_test_data(
    "data/login_data.xlsx",
    sheet_name="RegisterOrder"
)


def test_fdx(logged_in_page):

    order = register_data[1]

    overview_page = OverviewTodayPage(
        logged_in_page
    )

    overview_page.create_register(
        order["CustomerNumber"]
    )

    overview_page.fill_register_order(
        order
    )

    overview_page.select_order_type(
        order["OrderType"]
    )

    overview_page.create_order()

    overview_page.delete_order()