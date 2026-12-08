from playwright.sync_api import Page


class ApplicationManagementPage:

    def __init__(self, page: Page):

        self.page = page

        # Application Management
        self.application_management_tab = page.locator(
            "a"
        ).nth(5)

        self.edi_filter_tab = page.locator(
            'xpath=//*[@id="root"]/div/div/div/div/div[3]/div/a[3]'
        )

        # EDI Filter Fields
        self.minimum_pallet_input = page.locator(
            'input[name="minPallets"]'
        )

        self.postal_code_input = page.locator(
            'input[name="postalCode"]'
        )

        self.customer_number_input = page.get_by_role(
            "combobox"
        )

        self.country_dropdown = page.locator(
            '[role="button"][aria-haspopup="listbox"]'
        ).nth(0)

        self.edi_type_dropdown = page.locator(
            '[role="button"][aria-haspopup="listbox"]'
        ).nth(1)

        self.note_input = page.locator(
            'textarea[name="note"]'
        )

        self.save_button = page.get_by_role(
            "button",
            name="Save",
            exact=True
        )

    def click_application_management(self):

        self.application_management_tab.click()

    def click_edi_filter(self):

        self.edi_filter_tab.click()

    def click_edit_by_note(self, note):

        record = self.page.locator(
            "div.filterList"
        ).filter(
            has_text=note
        )

        record.locator(
            "div.actionItems a"
        ).nth(0).click()

    def create_edi_filter(self, data):

        self.minimum_pallet_input.fill(
            str(data["minPallets"])
        )

        self.customer_number_input.fill(
            str(data["customerNumber"])
        )

        self.page.wait_for_timeout(2000)

        self.customer_number_input.press(
            "Enter"
        )

        self.page.wait_for_timeout(2000)

        self.postal_code_input.fill(
            str(data["postalCode"])
        )

        self.country_dropdown.click()

        self.page.get_by_text(
            "Sweden",
            exact=True
        ).click()

        self.edi_type_dropdown.click()

        self.page.keyboard.type(
            "Incoming check"
        )

        self.page.keyboard.press(
            "Enter"
        )

        self.note_input.fill(
            str(data["note"])
        )

        self.save_button.click()

        self.page.wait_for_timeout(5000)

        saved_count = self.page.locator(
            "div.filterList",
            has_text=str(data["note"])
        ).count()

        assert saved_count > 0, (
            f"EDI Filter not created: "
            f"{data['note']}"
        )

        print("EDI Filter Create Verified")

    def edit_edi_filter(self, data):

        self.postal_code_input.fill(
            str(data["postalCode"])
        )

        self.country_dropdown.click()

        self.page.keyboard.type(
            str(data["country"])
        )

        self.page.keyboard.press(
            "Enter"
        )

        self.edi_type_dropdown.click()

        self.page.keyboard.type(
            str(data["ediType"])
        )

        self.page.keyboard.press(
            "Enter"
        )

        self.minimum_pallet_input.fill(
            str(data["minPallets"])
        )

        self.note_input.fill(
            str(data["note"])
        )

        self.save_button.click()

        self.page.wait_for_timeout(5000)

        updated_count = self.page.locator(
            "div.filterList",
            has_text=str(data["note"])
        ).count()

        assert updated_count > 0, (
            f"Edited note not found: "
            f"{data['note']}"
        )

        print("EDI Filter Edit Verified")