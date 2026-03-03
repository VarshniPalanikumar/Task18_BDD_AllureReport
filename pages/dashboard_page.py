import time

from selenium.webdriver.common.by import By
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

from pages.base_page import BasePage


class DashboardPage(BasePage):
    DASHBOARD_TEXT = (By.XPATH,"//*[normalize-space()='Dashboard']")
    PROFILE=(By.XPATH,"//div[@class='user-name-div']")
    LOGOUT = (By.XPATH,"//div[@class='user-profile-notify-container']//div[text()='Log out']")
    # POPUP_CLOSE_BTN = (By.XPATH, "//button[contains(@class,'close') or contains(@aria-label,'close')]")


    def close_popup_if_present(self):
        try:
            wait = WebDriverWait(self.driver, 10)
            close_btn = wait.until(
                EC.presence_of_element_located(
                    (By.XPATH, "//button[@aria-label='Close popup']")
                )
            )
            self.driver.execute_script("arguments[0].click();", close_btn)
            print("Popup closed using JS")
        except:
            print("Popup not present")

    def is_dashboard_displayed(self):
        return self.is_visible(self.DASHBOARD_TEXT)

    def logout(self):
        self.click_element(self.PROFILE)
        self.click_element(self.LOGOUT)