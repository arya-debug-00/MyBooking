from pages.order_filter_page import OrderFilterPage
from utils.data_loader import get_test_data


order_filter_data = get_test_data(
    "data/login_data.xlsx",
    sheet_name="OrderFilter"
)

filter_data = order_filter_data[0]


def test_order_filter(logged_in_page):

    order_filter_page = OrderFilterPage(
        logged_in_page
    )

    order_filter_page.filter_order(
        filter_data
    )