import logging
from pathlib import Path

from selenium import webdriver

from pages.directory_page import DirectoryPage
from pages.login_page import LoginPage
from pages.pim_page import PimPage
from utils.random_helpers import random_code, random_text


def test_orangehrm_e2e_selenium_python():
    logger = logging.getLogger("E2E")

    first_name = random_text("Prueba", 5)
    middle_name = random_text("mid", 4)
    last_name = random_text("Last", 5)
    employee_code = random_code(6)
    profile_image_path = Path(__file__).resolve().parents[1] / "utils" / "perfil.png"
    assert profile_image_path.exists(), "No existe la imagen de perfil en utils/perfil.png"

    logger.info(
        "Generated employee data: first_name=%s middle_name=%s last_name=%s employee_code=%s",
        first_name,
        middle_name,
        last_name,
        employee_code,
    )

    driver = webdriver.Chrome()

    try:
        login_page = LoginPage(driver)
        pim_page = PimPage(driver)
        directory_page = DirectoryPage(driver)

        logger.info("STEP 1: Login as admin")
        login_page.open()
        login_page.login("Admin", "admin123")

        logger.info("STEP 2: Create employee in PIM with profile photo")
        pim_page.open_add_employee()
        pim_page.create_employee(
            first_name,
            middle_name,
            last_name,
            employee_code,
            profile_image_path=str(profile_image_path),
        )
        pim_page.wait_employee_saved()

        logger.info("STEP 3: Search and validate employee in Directory")
        directory_page.open()
        directory_page.search_by_first_name_and_select(first_name, last_name)
        directory_page.open_employee_card(first_name, last_name)
        directory_page.assert_employee_visible_in_details(first_name, last_name)

        logger.info("E2E flow completed successfully")

    finally:
        logger.info("Closing browser")
        driver.quit()
