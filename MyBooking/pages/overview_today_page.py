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
