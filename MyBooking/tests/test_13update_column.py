from pages.update_column_page import (
    UpdateColumnPage
)


def test_update_column(logged_in_page):

    update_column_page = UpdateColumnPage(
        logged_in_page
    )

    update_column_page.update_driver_columns()

def test_restore_columns(logged_in_page):

    update_column_page = UpdateColumnPage(
        logged_in_page
    )

    update_column_page.restore_columns()