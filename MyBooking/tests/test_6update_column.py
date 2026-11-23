from pages.update_column_page import (
    UpdateColumnPage
)


def test_update_column(logged_in_page):

    page = logged_in_page

    update_column_page = UpdateColumnPage(
        page
    )

    update_column_page.update_driver_columns()