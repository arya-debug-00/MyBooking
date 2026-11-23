from playwright.sync_api import Page


class UpdateColumnPage:

    def __init__(self, page: Page):

        self.page = page

        # Overview Dispatch
        self.overview_dispatch_icon = page.locator(
            'a[original-title="Overview Dispatch"]'
        )

        # Update Columns Button
        self.update_columns_button = page.get_by_role(
            "button",
            name="Update Columns"
        )

        # Driver List Columns
        self.driver_columns = page.locator(
            "div.orderListGrid ul li"
        )

        # Driver List Panel
        self.driver_list_columns = page.locator(
            "div.orderListGrid"
        ).nth(2)


        # Right Button
        self.right_button = page.get_by_role(
            "button",
            name="Right"
        ).nth(1)


        # Modify Button
        self.modify_button = page.locator(
            'button.modifyButton'
        )

        # Columns to move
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

        self.unit_type = page.get_by_text(
            "Unit Type",
            exact=False
        ).first

        self.unit_name = page.get_by_text(
            "Unit Name",
            exact=False
        ).first

        self.mob_nbr = page.get_by_text(
            "Mob. Nbr.",
            exact=False
        ).first

        self.subcontr = page.get_by_text(
            "Subcontr.",
            exact=False
        ).first

        # Modify button
        self.modify_button = page.locator(
            "button.modifyButton"
        )

        # Order List Panel
        self.order_list_columns = page.locator(
            "div.orderListGrid"
        ).nth(0)

        # Order Right Button
        self.order_right_button = page.get_by_role(
            "button",
            name="Right"
        ).first

        self.order_list_columns_2 = page.locator(
            "div.orderListGrid"
        ).nth(4)

    def update_driver_columns(self):

        self.overview_dispatch_icon.click()

        print("Overview Dispatch clicked")

        self.page.wait_for_timeout(5000)

        self.update_columns_button.click()

        print("Update Columns clicked")
        self.update_order_list_columns()
        lists = self.page.locator("div.orderListGrid")

        print(
            "Order Grid Count:",
            lists.count()
        )

        for i in range(lists.count()):

            print(
                "GRID",
                i
            )

            try:
                print(
                    lists.nth(i).inner_text()
                )
            except:
                pass

        print(
            "Right buttons:",
            self.page.get_by_role(
                "button",
                name="Right"
            ).count()
        )

        self.page.wait_for_timeout(10000)

        # Cap. (Kg)

        self.cap_kg.click()

        print("Cap. (Kg) selected")

        self.right_button.click()

        self.page.wait_for_timeout(1000)

        # LM Unit nbr.

        self.lm_unit.click()

        print("LM Unit nbr. selected")

        self.right_button.click()

        self.page.wait_for_timeout(1000)

        # Local Unit ID

        self.local_unit.click()

        print("Local Unit ID selected")

        self.right_button.click()

        self.page.wait_for_timeout(1000)

        # Cap. (m3)

        self.cap_m3.click()

        print("Cap. (m3) selected")

        self.right_button.click()

        self.page.wait_for_timeout(1000)

        # Unit Type

        # Unit Type
        # Unit Type

        self.driver_list_columns.get_by_text(
            "Unit Type",
            exact=False
        ).click()

        print("Unit Type selected")

        self.page.wait_for_timeout(2000)

        self.right_button.click()

        print("Unit Type moved")

        # Unit Name

        self.page.get_by_text(
            "Unit Name",
            exact=False
        ).first.click()

        print("Unit Name selected")

        self.right_button.click()

        self.page.wait_for_timeout(1000)

        # Mob. Nbr.

        self.page.get_by_text(
            "Mob. Nbr.",
            exact=False
        ).first.click()

        print("Mob. Nbr. selected")

        self.right_button.click()

        self.page.wait_for_timeout(1000)

        # Subcontr.

        # Subcontr.

        self.driver_list_columns.get_by_text(
            "Subcontr.",
            exact=False
        ).click()

        print("Subcontr selected")

        self.page.wait_for_timeout(2000)

        self.right_button.click()

        print("Subcontr moved")


        print("Unwanted columns moved")

        self.modify_button.click()

        print("Modify clicked")

        self.page.wait_for_timeout(5000)

        driver_columns = [
            "Status",
            "View Location",
            "User ID"
        ]

        print("\n===== DRIVER LIST VERIFICATION =====")

        verified_count = 0

        for column in driver_columns:

            count = self.driver_list_columns.get_by_text(
                column,
                exact=False
            ).count()

            print(f"{column} : {count}")

            assert count > 0, f"{column} column missing"

            verified_count += 1

        print(
            f"Driver columns verified : "
            f"{verified_count}/{len(driver_columns)}"
        )


    # def update_order_list_columns(self):

    #         # Unit ID

    #         self.order_list_columns.get_by_text(
    #             "Unit ID",
    #             exact=False
    #         ).click()

    #         print("Unit ID selected")

    #         self.order_right_button.click()

    #         self.page.wait_for_timeout(1000)

    #         # Unit Type

    #         self.order_list_columns.get_by_text(
    #             "Unit Type",
    #             exact=False
    #         ).click()

    #         print("Unit Type selected")

    #         self.order_right_button.click()

    #         self.page.wait_for_timeout(1000)

    #         # Debet Lines

    #         self.order_list_columns.get_by_text(
    #             "Debet Lines",
    #             exact=False
    #         ).click()

    #         print("Debet Lines selected")

    #         self.order_right_button.click()

    #         self.page.wait_for_timeout(1000)

    #         # PU. Name

    #         self.order_list_columns.get_by_text(
    #             "PU. Name",
    #             exact=False
    #         ).click()

    #         print("PU. Name selected")

    #         self.order_right_button.click()

    #         self.page.wait_for_timeout(1000)

    #         # PU. Address

    #         self.order_list_columns.get_by_text(
    #             "PU. Address",
    #             exact=False
    #         ).click()

    #         print("PU. Address selected")

    #         self.order_right_button.click()

    #         self.page.wait_for_timeout(1000)

    #         # PU. PO code

    #         self.order_list_columns.get_by_text(
    #             "PU. PO code",
    #             exact=False
    #         ).click()

    #         print("PU. PO code selected")

    #         self.order_right_button.click()

    #         self.page.wait_for_timeout(1000)

    #         # PU. City

    #         self.order_list_columns.get_by_text(
    #             "PU. City",
    #             exact=False
    #         ).click()

    #         print("PU. City selected")

    #         self.order_right_button.click()

    #         self.page.wait_for_timeout(1000)

    #         # Date

    #         self.order_list_columns.get_by_text(
    #             "Date",
    #             exact=False
    #         ).click()

    #         print("Date selected")

    #         self.order_right_button.click()

    #         self.page.wait_for_timeout(1000)

    #         # Cust. Nbr (Parcels)

    #         self.order_list_columns.get_by_text(
    #             "Cust. Nbr (Parcels)",
    #             exact=False
    #         ).click()

    #         print("Cust. Nbr (Parcels) selected")

    #         self.order_right_button.click()

    #         self.page.wait_for_timeout(1000)

    #         # Cust. Nbr (Express)

    #         self.order_list_columns.get_by_text(
    #             "Cust. Nbr (Express)",
    #             exact=False
    #         ).click()

    #         print("Cust. Nbr (Express) selected")

    #         self.order_right_button.click()

    #         self.page.wait_for_timeout(1000)

    #         # Cust. Code

    #         self.order_list_columns.get_by_text(
    #             "Cust. Code",
    #             exact=False
    #         ).click()

    #         print("Cust. Code selected")

    #         self.order_right_button.click()

    #         self.page.wait_for_timeout(1000)

    #         # DEL. Name

    #         self.order_list_columns.get_by_text(
    #             "DEL. Name",
    #             exact=False
    #         ).click()

    #         print("DEL. Name selected")

    #         self.order_right_button.click()

    #         self.page.wait_for_timeout(1000)

    #         # DEL. Address

    #         self.order_list_columns.get_by_text(
    #             "DEL. Address",
    #             exact=False
    #         ).click()

    #         print("DEL. Address selected")

    #         self.order_right_button.click()

    #         self.page.wait_for_timeout(1000)

    #         # DEL. Po code

    #         self.order_list_columns.get_by_text(
    #             "DEL. Po code",
    #             exact=False
    #         ).click()

    #         print("DEL. Po code selected")

    #         self.order_right_button.click()

    #         self.page.wait_for_timeout(1000)

    #         # DEL. City

    #         self.order_list_columns.get_by_text(
    #             "DEL. City",
    #             exact=False
    #         ).click()

    #         print("DEL. City selected")

    #         self.order_right_button.click()

    #         self.page.wait_for_timeout(1000)

    #         # Subcontr.

    #         self.order_list_columns.get_by_text(
    #             "Subcontr.",
    #             exact=False
    #         ).click()

    #         print("Subcontr selected")

    #         self.order_right_button.click()

    #         self.page.wait_for_timeout(1000)

    #         # Nbr PAL

    #         self.order_list_columns.get_by_text(
    #             "Nbr PAL",
    #             exact=False
    #         ).click()

    #         print("Nbr PAL selected")

    #         self.order_right_button.click()

    #         self.page.wait_for_timeout(1000)

    #         # Nbr HPA

    #         self.order_list_columns.get_by_text(
    #             "Nbr HPA",
    #             exact=False
    #         ).click()

    #         print("Nbr HPA selected")

    #         self.order_right_button.click()

    #         self.page.wait_for_timeout(1000)

    #         # Nbr QPA

    #         self.order_list_columns.get_by_text(
    #             "Nbr QPA",
    #             exact=False
    #         ).click()

    #         print("Nbr QPA selected")

    #         self.order_right_button.click()

    #         self.page.wait_for_timeout(1000)

    #         print("Order List Columns updated")


    def update_order_list_columns(self):

            # GRID 0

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

            lists = self.page.locator("div.orderListGrid")

            print("===== AFTER GRID 0 =====")

            for i in range(lists.count()):

                print("GRID", i)

                try:
                    print(lists.nth(i).inner_text())
                except:
                    pass

            for column in columns_grid_0:

                self.order_list_columns.get_by_text(
                    column,
                    exact=False
                ).click()

                print(f"{column} selected")

                self.order_right_button.click()

                self.page.wait_for_timeout(500)

            # GRID 1

            # GRID 1

            lists = self.page.locator("div.orderListGrid")

            print("===== LM DEBUG =====")

            for i in range(lists.count()):

                print("GRID", i)

                try:
                    text = lists.nth(i).inner_text()

                    if "Lm" in text or "LM" in text:
                        print("FOUND LM IN GRID", i)

                    print(text)

                except:
                    pass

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

                print(f"{column} selected")

                self.order_right_button.click()

                self.page.wait_for_timeout(500)

            print("Order List Columns updated")

            assert self.order_list_columns.get_by_text(
                "Order ID",
                exact=False
            ).count() > 0

            assert self.order_list_columns.get_by_text(
                "Status",
                exact=False
            ).count() > 0

            assert self.order_list_columns.get_by_text(
                "Order Type",
                exact=False
            ).count() > 0

            print("Order List Columns verified")

            order_columns = [
                "Order ID",
                "Status",
                "Order Type"
            ]

            print("\n===== ORDER LIST VERIFICATION =====")

            verified_count = 0

            for column in order_columns:

                count = self.order_list_columns.get_by_text(
                    column,
                    exact=False
                ).count()

                print(f"{column} : {count}")

                assert count > 0, f"{column} column missing"

                verified_count += 1

            print(
                f"Order columns verified : "
                f"{verified_count}/{len(order_columns)}"
            )