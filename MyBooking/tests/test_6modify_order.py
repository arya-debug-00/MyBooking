from pages.overview_today_page import OverviewTodayPage
from utils.data_loader import get_test_data


register_data = get_test_data(
    "data/login_data.xlsx",
    sheet_name="RegisterOrder"
)

modified_data = get_test_data(
    "data/login_data.xlsx",
    sheet_name="ModifiedOrder"
)

order_data = register_data[1]

updated_order_data = modified_data[0]


def test_modify_order(logged_in_page):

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

    overview_page.modify_order(
        updated_order_data
    )