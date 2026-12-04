from playwright.sync_api import Page


class OverviewTodayPage:

    def __init__(self, page: Page):
        self.page = page

        # Overview Today icon
        self.overview_today_icon = page.locator('a[original-title="Overview Today"]')

        # Register link
        self.register_button = page.get_by_text(
            "Register",
            exact=True
        )

        # Customer Number search box
        self.customer_box = page.locator(
            'input[id="customers"]'
        )

        # Create button
        self.create_button = page.get_by_role(
            "button",
            name="Create"
        )

        # Address
        self.address_input = page.locator(
            'input[id="address"]'
        )

        # Postal Code
        self.postal_code_input = page.locator(
            'input[name="postalCode"]'
        )

        # Weight
        self.weight_input = page.locator(
            'input[name="weight"]'
        )

        # Parcels
        self.parcels_input = page.locator(
            'input[name="parcels"]'
        )

        # Pallets
        self.pallets_input = page.locator(
            'input[name="pallets"]'
        )

        # Create Order
        self.create_order_button = page.get_by_role("button",name="Create Order")


        # STK Checkbox
        self.stk_checkbox = page.get_by_text(
            "Styckegods",
            exact=True
        )

        # FDX Checkbox
        self.fdx_checkbox = page.get_by_text(
            "FDX",
            exact=True
        )

        # Created Order Header
        self.created_order_header = page.locator(
            "label.text-white"
        ).first

        # Delete Order Button
        self.delete_order_button = page.get_by_role(
            "button",
            name="Delete order"
        ).first

        # Confirm Delete Button
        self.confirm_delete_button = page.get_by_role(
            "button",
            name="Confirm"
        )

        # Reject Order Button
        self.reject_order_button = page.get_by_role(
            "button",
            name="Reject order"
        ).first

        # Forbidden Goods Radio Button
        self.forbidden_goods_radio = page.locator(
        'input[value="7B;101;"]'
        )

        # Reject Reason Radio Button
        self.reject_reason_radio = page.get_by_role(
            "radio"
        ).nth(2)

        # Reject OK Button
        self.reject_ok_button = page.get_by_role(
            "button",
            name="Ok"
        )

        # Reject Confirmation Button
        self.reject_ok_button = page.get_by_role(
            "button",
            name="Ok"
        )

        # Accept Order Button
        self.accept_order_button = page.get_by_role(
            "button",
            name="Accept",
            exact=True
        )

        # Accepted Order Card
        self.accepted_order_card = page.locator(
            "div.booking-details"
        ).first

        # Modify Order Button
        self.modify_order_button = page.get_by_role(
            "button",
            name="Modify order"
        ).first

        # Update Order Button
        self.update_order_button = page.get_by_text(
            "Update Order",
            exact=True
        )

        # Accept And Open Document Button
        self.accept_open_document_button = page.get_by_role(
            "button",
            name="Accept and open document"
        )

        # View Document Button
        self.view_document_button = page.get_by_role(
            "button",
            name="View document"
        )

        # Accept And Add Note Button
        self.accept_add_note_button = page.get_by_role(
            "button",
            name="Accept and add note"
        )

        # Note Input Box
        self.note_input = page.get_by_role(
            "textbox",
            name="Note"
        )

        # Note OK Button
        self.note_ok_button = page.get_by_role(
            "button",
            name="Ok"
        )

    def create_register(self, customer_number):

        if "overview-today/register" not in self.page.url:

            print("Current URL:", self.page.url)

            print(
                "Overview Today Count:",
                self.overview_today_icon.count()
            )

            self.overview_today_icon.click()

            print("Overview Today clicked")

            self.page.wait_for_timeout(3000)

            self.register_button.click()
            
            print("Register clicked")

            self.page.wait_for_timeout(3000)

        else:

            print("Already on Register page")

        self.customer_box.click()

        self.customer_box.fill(str(customer_number))

        print("Customer Number:", customer_number)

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

        print("Address:", data["Address"])
        print("PostalCode:", data["PostalCode"])
        print("Weight:", data["Weight"])
        print("Parcels:", data["Parcels"])
        print("Pallets:", data["Pallets"])  

    def select_order_type(self, order_type):

        checkboxes = self.page.locator(
            'input.PrivateSwitchBase-input'
        )

        print("Checkbox count:", checkboxes.count())

        if order_type.upper() == "STK":

            checkboxes.nth(2).check()

            is_checked = checkboxes.nth(2).is_checked()

            print("STK checked:", is_checked)

            assert is_checked, "STK checkbox not selected"

            print("STK selection verified")

        elif order_type.upper() == "FDX":

            checkboxes.nth(3).check()

            is_checked = checkboxes.nth(3).is_checked()

            print("FDX checked:", is_checked)

            assert is_checked, "FDX checkbox not selected"

            print("FDX selection verified")


    def create_order(self):

        self.create_order_button.click()

        print("Create Order clicked")

        self.page.wait_for_timeout(5000)

        order_header = self.created_order_header.inner_text()

        print("Created Order Number:", order_header)

        assert self.created_order_header.count() > 0, (
            "Order was not created"
        )

        assert ">>" in order_header, (
            "Order Header not generated"
        )

        print(
            f"FDX Order Creation Verified - {order_header}"
        )


    def delete_order(self):

        order_header = self.created_order_header.inner_text()

        print("Deleting Order:", order_header)

        self.delete_order_button.click()

        print("Delete Order clicked")

        self.page.wait_for_timeout(2000)

        self.confirm_delete_button.click()

        print("Confirm clicked")

        self.page.wait_for_timeout(5000)

        print(
            f"Order Deleted Successfully - {order_header}"
        )
        

    def reject_order(self):

        order_header = self.created_order_header.inner_text()

        print("Created Order:", order_header)

        self.page.wait_for_timeout(3000)

        self.reject_order_button.click()

        print("Reject Order clicked")

        self.page.wait_for_timeout(3000)

        self.reject_reason_radio.click()

        print("Reject reason selected")

        self.page.wait_for_timeout(2000)

        self.reject_ok_button.click()

        print("Reject confirmed")

        self.page.wait_for_timeout(5000)

        print(
            f"Order Rejected Successfully - {order_header}"
        )

        self.delete_order()

        print(
            f"Order Rejected And Deleted Successfully - {order_header}"
        )


    def accept_order(self):

        order_header = self.created_order_header.inner_text()

        print("Created Order:", order_header)

        self.accept_order_button.click()

        print("Accept Order clicked")

        self.page.wait_for_timeout(5000)

        print(
            f"Order Accepted Successfully - {order_header}"
        )

        self.delete_order()

        print(
            f"Accepted Order Deleted Successfully - {order_header}"
        )

    def modify_order(self, data):

        order_header = self.created_order_header.inner_text()

        print("Modifying Order:", order_header)

        self.modify_order_button.click()

        print("Modify Order clicked")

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

        print("Modified Address:", data["Address"])
        print("Modified PostalCode:", data["PostalCode"])
        print("Modified Weight:", data["Weight"])
        print("Modified Parcels:", data["Parcels"])
        print("Modified Pallets:", data["Pallets"])

        self.update_order_button.click()

        

        print("Update Order clicked")

        self.page.wait_for_timeout(5000)

        print("Current URL:", self.page.url)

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

        order_header = self.created_order_header.inner_text()

        print("Created Order:", order_header)

        with self.page.expect_popup() as popup_info:

            self.accept_open_document_button.click()

        document_page = popup_info.value

        document_page.wait_for_load_state()

        print(
            "Document URL:",
            document_page.url
        )

        assert "view-pdf?id=" in document_page.url, (
            "Document page not opened"
        )

        print(
            f"Document Opened Successfully - {order_header}"
        )

        document_page.close()

        print("Document tab closed")

        self.delete_order()

        print(
            f"Accepted Document Order Deleted Successfully - {order_header}"
        )

    def view_document(self):

        order_header = self.created_order_header.inner_text()

        print("Created Order:", order_header)

        with self.page.expect_popup() as popup_info:

            self.view_document_button.click()

        document_page = popup_info.value

        document_page.wait_for_load_state()

        print(
            "Document URL:",
            document_page.url
        )

        assert "view-pdf?id=" in document_page.url, (
            "Document page not opened"
        )

        print(
            f"Document Viewed Successfully - {order_header}"
        )

        document_page.close()

        print("Document tab closed")

        self.delete_order()

        print(
            f"Viewed Document Order Deleted Successfully - {order_header}"
        )

    def accept_and_add_note(self):

        order_header = self.created_order_header.inner_text()

        print("Created Order:", order_header)

        self.accept_add_note_button.click()

        print("Accept And Add Note clicked")

        self.page.wait_for_timeout(3000)

        self.note_input.fill("TEST NOTE")

        print("TEST NOTE entered")

        self.page.wait_for_timeout(1000)

        self.note_ok_button.click()

        print("Note OK clicked")

        self.page.wait_for_timeout(5000)

        print(
            f"Note Added Successfully - {order_header}"
        )

        self.delete_order()

        print(
            f"Note Order Deleted Successfully - {order_header}"
        )

    