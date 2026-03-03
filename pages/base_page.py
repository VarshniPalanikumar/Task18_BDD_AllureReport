from selenium.common import TimeoutException
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


class BasePage:
    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 10)

    def click_element(self, locator):
        try:
          self.wait.until(EC.element_to_be_clickable(locator)).click()
        except TimeoutException:
            raise Exception(f"Element not clickable: {locator}")

    def send_keys(self,locator,value):
        try:
           element= self.wait.until(EC.visibility_of_element_located(locator))
           element.clear()
           element.send_keys(value)
        except TimeoutException:
            raise Exception(f"Not able to enter value into: {locator}")

    def is_visible(self,locator):
        try:
            return self.wait.until(EC.visibility_of_element_located(locator)).is_displayed()
        except TimeoutException:
            print("Element not visible")
            return False
