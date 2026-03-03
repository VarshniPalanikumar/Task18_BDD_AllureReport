import time

from selenium.webdriver.common.by import By
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

from pages.base_page import BasePage


class LoginPage(BasePage):
    EMAIL_BOX = (By.XPATH,"//div[@class='email-input']//input")
    PASSWORD_BOX =(By.XPATH,"//div[@class='password-input']//input")
    SUBMIT_BUTTON = (By.XPATH,"//div[@class='sign-in-btn-container']//button")
    EMAIL_ERROR = (By.XPATH,"//div[@class='email-input']//p[contains(text(),'*Incorrect email!')]")
    PASSWORD_ERROR = (By.XPATH,"//div[@class='password-input']//p[contains(text(),'required')]")

    def enter_email(self, email):
        self.send_keys(self.EMAIL_BOX, email)

    def enter_password(self, password):
        self.send_keys(self.PASSWORD_BOX, password)

    def click_submit_button(self):
        self.click_element(self.SUBMIT_BUTTON)
        time.sleep(5)

    def get_email_error_message(self):
        return self.is_visible(self.EMAIL_ERROR)

    def get_password_error_message(self):
        return self.is_visible(self.PASSWORD_ERROR)
    