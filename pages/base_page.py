import logging

from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait


class BasePage:
    def __init__(self, driver, timeout=25):
        self.driver = driver
        self.wait = WebDriverWait(driver, timeout)
        self.logger = logging.getLogger(self.__class__.__name__)

    def visit(self, url):
        self.logger.info("Open URL: %s", url)
        self.driver.get(url)

    def wait_visible(self, by, value):
        self.logger.info("Wait visible: by=%s value=%s", by, value)
        return self.wait.until(EC.visibility_of_element_located((by, value)))

    def wait_clickable(self, by, value):
        self.logger.info("Wait clickable: by=%s value=%s", by, value)
        return self.wait.until(EC.element_to_be_clickable((by, value)))

    def click(self, by, value):
        self.logger.info("Click: by=%s value=%s", by, value)
        self.wait_clickable(by, value).click()

    def type(self, by, value, text, clear_first=False):
        masked_text = "***" if "password" in value.lower() else text
        self.logger.info("Type: by=%s value=%s text=%s", by, value, masked_text)
        element = self.wait_visible(by, value)
        if clear_first:
            element.clear()
        element.send_keys(text)

    def get_text(self, by, value):
        self.logger.info("Get text: by=%s value=%s", by, value)
        return self.wait_visible(by, value).text

    def wait_url_contains(self, fragment):
        self.logger.info("Wait URL contains: %s", fragment)
        self.wait.until(EC.url_contains(fragment))

    def find_elements(self, by, value):
        self.logger.info("Find elements: by=%s value=%s", by, value)
        return self.driver.find_elements(by, value)
