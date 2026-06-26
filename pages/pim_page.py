from pathlib import Path

from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC

from pages.base_page import BasePage


class PimPage(BasePage):
    PIM_MENU = (By.XPATH, "//span[normalize-space()='PIM']")
    ADD_BUTTON = (By.XPATH, "//button[normalize-space()='Add']")

    FIRST_NAME = (By.NAME, "firstName")
    MIDDLE_NAME = (By.NAME, "middleName")
    LAST_NAME = (By.NAME, "lastName")

    EMPLOYEE_ID_INPUT = (
        By.XPATH,
        "//label[normalize-space()='Employee Id']/../following-sibling::div/input",
    )
    PROFILE_PHOTO_INPUT = (By.XPATH, "//input[@type='file']")
    SAVE_BUTTON = (By.CSS_SELECTOR, "button[type='submit']")
    PERSONAL_DETAILS_TITLE = (By.XPATH, "//h6[normalize-space()='Personal Details']")

    def open_add_employee(self):
        self.click(*self.PIM_MENU)
        self.click(*self.ADD_BUTTON)

    def upload_profile_photo(self, image_path):
        absolute_path = str(Path(image_path).resolve())
        file_input = self.wait.until(EC.presence_of_element_located(self.PROFILE_PHOTO_INPUT))
        file_input.send_keys(absolute_path)

    def create_employee(self, first_name, middle_name, last_name, employee_id, profile_image_path=None):
        self.type(*self.FIRST_NAME, text=first_name)
        self.type(*self.MIDDLE_NAME, text=middle_name)
        self.type(*self.LAST_NAME, text=last_name)

        self.type(*self.EMPLOYEE_ID_INPUT, text=employee_id, clear_first=True)
        if profile_image_path:
            self.upload_profile_photo(profile_image_path)
        self.click(*self.SAVE_BUTTON)

    def wait_employee_saved(self):
        self.wait_url_contains("/pim/viewPersonalDetails/empNumber/")
        self.wait_visible(*self.PERSONAL_DETAILS_TITLE)
