from playwright.sync_api import Page


class OverviewTodayPage:

    def __init__(self, page: Page):

        self.page = page

        # Navigation
        self.overview_today_icon = page.locator(
            'a[original-title="Overview Today"]'
        )

        self.register_button = page.get_by_text(
            "Register",
            exact=True
        )

        # Customer
        self.customer_box = page.locator(
            'input[id="customers"]'
        )

        # Order Actions
        self.create_button = page.get_by_role(
            "button",
            name="Create"
        )

        self.create_order_button = page.get_by_role(
            "button",
            name="Create Order"
        )

        self.update_order_button = page.get_by_text(
            "Update Order",
            exact=True
        )

        # Order Inputs
        self.address_input = page.locator(
            'input[id="address"]'
        )

        self.postal_code_input = page.locator(
            'input[name="postalCode"]'
        )

        self.weight_input = page.locator(
            'input[name="weight"]'
        )

        self.parcels_input = page.locator(
            'input[name="parcels"]'
        )

        self.pallets_input = page.locator(
            'input[name="pallets"]'
        )

        # Checkbox Options
        self.stk_checkbox = page.get_by_text(
            "Styckegods",
            exact=True
        )

        self.fdx_checkbox = page.get_by_text(
            "FDX",
            exact=True
        )

        # Order Information
        self.created_order_header = page.locator(
            "label.text-white"
        ).first

        # Delete Order
        self.delete_order_button = page.get_by_role(
            "button",
            name="Delete order"
        ).first

        self.confirm_delete_button = page.get_by_role(
            "button",
            name="Confirm"
        )

        # Reject Order
        self.reject_order_button = page.get_by_role(
            "button",
            name="Reject order"
        ).first

        self.forbidden_goods_radio = page.locator(
            'input[value="7B;101;"]'
        )

        self.reject_reason_radio = page.get_by_role(
            "radio"
        ).nth(2)

        self.reject_ok_button = page.get_by_role(
            "button",
            name="Ok"
        )

        # Accept Order
        self.accept_order_button = page.get_by_role(
            "button",
            name="Accept",
            exact=True
        )

        self.accepted_order_card = page.locator(
            "div.booking-details"
        ).first

        # Modify Order
        self.modify_order_button = page.get_by_role(
            "button",
            name="Modify order"
        ).first

        # Accept & Open Document
        self.accept_open_document_button = page.get_by_role(
            "button",
            name="Accept and open document"
        )

        # View Document
        self.view_document_button = page.get_by_role(
            "button",
            name="View document"
        )

        # Accept & Add Note
        self.accept_add_note_button = page.get_by_role(
            "button",
            name="Accept and add note"
        )

        self.note_input = page.get_by_role(
            "textbox",
            name="Note"
        )

        self.note_ok_button = page.get_by_role(
            "button",
            name="Ok"
        )

        # View Tracking
        self.view_tracking_button = page.get_by_role(
            "button",
            name="View tracking"
        )

        self.events_section = page.get_by_text(
            "Events",
            exact=True
        )

        # Event Tracking Delete Button
        self.event_tracking_delete_button = page.locator(
            '[aria-label="Delete order"]'
        ).first

    def create_register(self, customer_number):

        if "overview-today/register" not in self.page.url:

            self.overview_today_icon.click()

            print("Overview Today clicked")

            self.page.wait_for_timeout(3000)

            self.register_button.click()

            print("Register clicked")

            self.page.wait_for_timeout(3000)

        else:

            print("Already on Register page")

        self.customer_box.click()

        self.customer_box.fill(
            str(customer_number)
        )

        self.page.wait_for_timeout(3000)

        self.page.keyboard.press("ArrowDown")
        self.page.keyboard.press("Enter")

        self.page.wait_for_timeout(2000)

        self.create_button.click()

        print("Create clicked")

        self.page.wait_for_timeout(5000)

    def fill_register_order(self, data):

        self.address_input.fill(
            str(data["Address"])
        )

        self.postal_code_input.fill(
            str(data["PostalCode"])
        )

        self.weight_input.fill(
            str(data["Weight"])
        )

        self.parcels_input.fill(
            str(data["Parcels"])
        )

        self.pallets_input.fill(
            str(data["Pallets"])
        )

        print("Order Form Filled")

    def select_order_type(self, order_type):

        checkboxes = self.page.locator(
            "input.PrivateSwitchBase-input"
        )

        if order_type.upper() == "STK":

            checkboxes.nth(2).check()

            is_checked = checkboxes.nth(2).is_checked()

            assert is_checked, (
                "STK checkbox not selected"
            )

            print("STK Selection Verified")

        elif order_type.upper() == "FDX":

            checkboxes.nth(3).check()

            is_checked = checkboxes.nth(3).is_checked()

            assert is_checked, (
                "FDX checkbox not selected"
            )

            print("FDX Selection Verified")

    def create_order(self):

        self.create_order_button.click()

        self.page.wait_for_timeout(5000)

        order_header = (
            self.created_order_header.inner_text()
        )

        assert (
            self.created_order_header.count() > 0
        ), "Order was not created"

        assert ">>" in order_header, (
            "Order Header not generated"
        )

        print(
            f"Order Creation Verified - {order_header}"
        )

    def delete_order(self):

        order_header = (
            self.created_order_header.inner_text()
        )

        self.delete_order_button.click()

        self.page.wait_for_timeout(2000)

        self.confirm_delete_button.click()

        self.page.wait_for_timeout(5000)

        print(
            f"Order Deleted Successfully - {order_header}"
        )

    def reject_order(self):

        order_header = (
            self.created_order_header.inner_text()
        )

        self.reject_order_button.click()

        self.page.wait_for_timeout(3000)

        self.reject_reason_radio.click()

        self.page.wait_for_timeout(2000)

        self.reject_ok_button.click()

        self.page.wait_for_timeout(5000)

        print(
            f"Order Rejected Successfully - {order_header}"
        )

        self.delete_order()

        print(
            f"Order Rejected And Deleted Successfully - {order_header}"
        )

    def accept_order(self):

        order_header = (
            self.created_order_header.inner_text()
        )

        self.accept_order_button.click()

        self.page.wait_for_timeout(5000)

        print(
            f"Order Accepted Successfully - {order_header}"
        )

        self.delete_order()

        print(
            f"Accepted Order Deleted Successfully - {order_header}"
        )

    def modify_order(self, data):

        order_header = (
            self.created_order_header.inner_text()
        )

        self.modify_order_button.click()

        self.page.wait_for_timeout(5000)

        self.address_input.fill(
            str(data["Address"])
        )

        self.postal_code_input.fill(
            str(data["PostalCode"])
        )

        self.weight_input.fill(
            str(data["Weight"])
        )

        self.parcels_input.fill(
            str(data["Parcels"])
        )

        self.pallets_input.fill(
            str(data["Pallets"])
        )

        self.update_order_button.click()

        self.page.wait_for_timeout(5000)

        assert "register" in self.page.url, (
            "Order update failed"
        )

        print(
            f"Order Updated Successfully - {order_header}"
        )

        self.delete_order()

        print(
            f"Modified Order Deleted Successfully - {order_header}"
        )

    def accept_and_open_document(self):

        order_header = (
            self.created_order_header.inner_text()
        )

        with self.page.expect_popup() as popup_info:

            self.accept_open_document_button.click()

        document_page = popup_info.value

        document_page.wait_for_load_state()

        assert (
            "view-pdf?id="
            in document_page.url
        ), "Document page not opened"

        document_page.close()

        self.delete_order()

        print(
            f"Accepted Document Order Deleted Successfully - {order_header}"
        )

    def view_document(self):

        order_header = (
            self.created_order_header.inner_text()
        )

        with self.page.expect_popup() as popup_info:

            self.view_document_button.click()

        document_page = popup_info.value

        document_page.wait_for_load_state()

        assert (
            "view-pdf?id="
            in document_page.url
        ), "Document page not opened"

        document_page.close()

        self.delete_order()

        print(
            f"Viewed Document Order Deleted Successfully - {order_header}"
        )

    def accept_and_add_note(self):

        order_header = (
            self.created_order_header.inner_text()
        )

        self.accept_add_note_button.click()

        self.page.wait_for_timeout(3000)

        self.note_input.fill(
            "TEST NOTE"
        )

        self.note_ok_button.click()

        self.page.wait_for_timeout(5000)

        print(
            f"Note Added Successfully - {order_header}"
        )

        self.delete_order()

        print(
            f"Note Order Deleted Successfully - {order_header}"
        )

    def view_tracking(self):

        order_header = self.created_order_header.inner_text()

        print(
            f"Created Order: {order_header}"
        )

        self.view_tracking_button.click()

        print("View Tracking clicked")

        self.page.wait_for_timeout(5000)

        assert self.events_section.count() > 0, (
            "Tracking page not opened"
        )

        print("Events Section Verified")

        print(
            f"Tracking Viewed Successfully - {order_header}"
        )

        self.event_tracking_delete_button.click()

        print("Delete Order clicked")

        self.page.wait_for_timeout(2000)

        self.confirm_delete_button.click()

        print("Confirm clicked")

        self.page.wait_for_timeout(5000)

        print(
            f"Tracking Order Deleted Successfully - {order_header}"
        )

        self.page.goto(
            "https://internal.qa.bring.services/mybooking/overview-today/register"
        )

        self.page.wait_for_timeout(3000)

        print(
            "Returned To Register Page"
        )