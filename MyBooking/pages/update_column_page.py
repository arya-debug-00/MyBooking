from playwright.sync_api import Page


class UpdateColumnPage:

    def __init__(self, page: Page):

        self.page = page

        # Navigation
        self.overview_dispatch_icon = page.locator(
            'a[original-title="Overview Dispatch"]'
        )

        # Update Columns Button
        self.update_columns_button = page.get_by_text(
            "Update Columns",
            exact=True
        )

        # Driver List
        self.driver_list_columns = page.locator(
            "div.orderListGrid"
        ).nth(2)

        self.right_button = page.get_by_role(
            "button",
            name="Right"
        ).nth(1)

        # Order List
        self.order_list_columns = page.locator(
            "div.orderListGrid"
        ).nth(0)

        self.order_right_button = page.get_by_role(
            "button",
            name="Right"
        ).first

        # Save
        self.modify_button = page.locator(
            "button.modifyButton"
        )

        # Driver Columns
        self.cap_kg = page.get_by_text(
            "Cap. (Kg)",
            exact=False
        )

        self.lm_unit = page.get_by_text(
            "LM Unit nbr.",
            exact=False
        )

        self.local_unit = page.get_by_text(
            "Local Unit ID",
            exact=False
        )

        self.cap_m3 = page.get_by_text(
            "Cap. (m3)",
            exact=False
        )

        # Hidden Driver List
        self.hidden_driver_list_columns = page.locator(
            "div.orderListGrid"
        ).nth(3)

        # Hidden Order List
        self.hidden_order_list_columns = page.locator(
            "div.orderListGrid"
        ).nth(1)

        # Left Button
        self.left_button = page.get_by_role(
            "button",
            name="Left"
        ).nth(1)

        # Order Left Button
        self.order_left_button = page.get_by_role(
            "button",
            name="Left"
        ).first

    def update_driver_columns(self):

        self.page.goto(
            "https://internal.qa.bring.services/mybooking/overview-dispatch/"
        )

        print("Update Columns opened")

        self.page.wait_for_timeout(5000)
        # print(
        #     "Update Columns Count:",
        #     self.update_columns_button.count()
        # )
        # self.update_columns_button.click()
        

        self.page.wait_for_timeout(3000)

        self.update_order_list_columns()

        # Driver List Columns

        self.cap_kg.click()
        self.right_button.click()

        self.lm_unit.click()
        self.right_button.click()

        self.local_unit.click()
        self.right_button.click()

        self.cap_m3.click()
        self.right_button.click()

        self.driver_list_columns.get_by_text(
            "Unit Type",
            exact=False
        ).click()

        self.right_button.click()

        self.driver_list_columns.get_by_text(
            "Unit Name",
            exact=False
        ).click()

        self.right_button.click()

        self.driver_list_columns.get_by_text(
            "Mob. Nbr.",
            exact=False
        ).click()

        self.right_button.click()

        self.driver_list_columns.get_by_text(
            "Subcontr.",
            exact=False
        ).click()

        self.right_button.click()

        self.modify_button.click()

        self.page.wait_for_timeout(5000)

        driver_columns = [
            "Status",
            "View Location",
            "User ID"
        ]

        for column in driver_columns:

            count = self.driver_list_columns.get_by_text(
                column,
                exact=False
            ).count()

            assert count > 0, (
                f"{column} column missing"
            )

        print("Driver List Columns verified")

        print("Columns Updated Successfully")

    def update_order_list_columns(self):

        columns_grid_0 = [
            "Unit ID",
            "Unit Type",
            "Debet Lines",
            "PU. Name",
            "PU. Address",
            "PU. PO code",
            "PU. City",
            "Date",
            "Cust. Nbr (Parcels)",
            "Cust. Nbr (Express)",
            "Cust. Code",
            "DEL. Name",
            "DEL. Address",
            "DEL. Po code",
            "DEL. City",
            "Subcontr.",
            "Nbr PAL",
            "Nbr HPA",
            "Nbr QPA"
        ]

        for column in columns_grid_0:

            self.order_list_columns.get_by_text(
                column,
                exact=False
            ).click()

            self.order_right_button.click()

            self.page.wait_for_timeout(500)

        columns_grid_1 = [
            "Lm",
            "Highest Pallet",
            "Long Goods",
            "M3",
            "PL",
            "Shipm. ID/CMR",
            "ADR 1",
            "ADR 2",
            "ADR 3",
            "ADR 4",
            "Cust. Ref.",
            "Nbr POS",
            "Attachment",
            "Info. Order",
            "Info. Loc.",
            "Dispatch Instr.",
            "Driver Instr.",
            "Price 1",
            "Price 2",
            "Weight",
            "Nbr PCS",
            "Phone",
            "Email",
            "Alystra Order Nbr",
            "Start Time",
            "End Time"
        ]

        for column in columns_grid_1:

            self.order_list_columns.get_by_text(
                column,
                exact=False
            ).click()

            self.order_right_button.click()

            self.page.wait_for_timeout(500)

        order_columns = [
            "Order ID",
            "Status",
            "Order Type"
        ]

        for column in order_columns:

            count = self.order_list_columns.get_by_text(
                column,
                exact=False
            ).count()

            assert count > 0, (
                f"{column} column missing"
            )

        print("Order List Columns verified")

    def restore_columns(self):

        self.page.goto(
            "https://internal.qa.bring.services/mybooking/overview-dispatch/"
        )

        print("Restore Columns opened")

        self.page.wait_for_timeout(5000)

        # Order List Columns

        order_columns = [
            "Unit ID",
            "Unit Type",
            "Debet Lines",
            "PU. Name",
            "PU. Address",
            "PU. PO code",
            "PU. City",
            "Date",
            "Cust. Nbr (Parcels)",
            "Cust. Nbr (Express)",
            "Cust. Code",
            "DEL. Name",
            "DEL. Address",
            "DEL. Po code",
            "DEL. City",
            "Subcontr.",
            "Nbr PAL",
            "Nbr HPA",
            "Nbr QPA",
            "Lm",
            "Highest Pallet",
            "Long Goods",
            "M3",
            "PL",
            "Shipm. ID/CMR",
            "ADR 1",
            "ADR 2",
            "ADR 3",
            "ADR 4",
            "Cust. Ref.",
            "Nbr POS",
            "Attachment",
            "Info. Order",
            "Info. Loc.",
            "Dispatch Instr.",
            "Driver Instr.",
            "Price 1",
            "Price 2",
            "Weight",
            "Nbr PCS",
            "Phone",
            "Email",
            "Alystra Order Nbr",
            "Start Time",
            "End Time"
        ]

        for column in order_columns:

            self.hidden_order_list_columns.get_by_text(
                column,
                exact=False
            ).click()

            self.order_left_button.click()

            self.page.wait_for_timeout(300)

        # Driver List Columns

        driver_columns = [
            "Cap. (Kg)",
            "LM Unit nbr.",
            "Local Unit ID",
            "Cap. (m3)",
            "Unit Type",
            "Unit Name",
            "Mob. Nbr.",
            "Subcontr."
        ]

        for column in driver_columns:

            self.hidden_driver_list_columns.get_by_text(
                column,
                exact=False
            ).click()

            self.left_button.click()

            self.page.wait_for_timeout(300)

        self.modify_button.click()

        self.page.wait_for_timeout(3000)

        print("Columns Restored Successfully")