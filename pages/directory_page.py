from selenium.webdriver.common.by import By

from pages.base_page import BasePage


class DirectoryPage(BasePage):
    DIRECTORY_MENU = (By.XPATH, "//span[normalize-space()='Directory']")
    SEARCH_BUTTON = (By.XPATH, "//button[normalize-space()='Search']")
    APP_ROOT = (By.ID, "app")

    def _employee_name_input_locator(self):
        return (
            By.XPATH,
            "//label[normalize-space()='Employee Name']/../following-sibling::div//input",
        )

    def _suggestion_locator(self, first_name, last_name):
        return (
            By.XPATH,
            f"//div[@role='option']//span[contains(normalize-space(),'{first_name}') and contains(normalize-space(),'{last_name}')]"
            f" | //div[@role='option']//span[contains(normalize-space(),'{first_name}')]",
        )

    def _employee_card_locator(self, first_name, last_name):
        return (
            By.XPATH,
            f"//p[contains(normalize-space(),'{first_name}') and contains(normalize-space(),'{last_name}')]",
        )

    def open(self):
        self.click(*self.DIRECTORY_MENU)

    def search_by_first_name_and_select(self, first_name, last_name):
        self.type(*self._employee_name_input_locator(), text=first_name, clear_first=True)
        self.click(*self._suggestion_locator(first_name, last_name))
        self.click(*self.SEARCH_BUTTON)

    def open_employee_card(self, first_name, last_name):
        self.click(*self._employee_card_locator(first_name, last_name))

    def assert_employee_visible_in_details(self, first_name, last_name):
        self.wait_visible(*self._employee_card_locator(first_name, last_name))
        app_text = self.get_text(*self.APP_ROOT)
        assert first_name in app_text
        assert last_name in app_text
