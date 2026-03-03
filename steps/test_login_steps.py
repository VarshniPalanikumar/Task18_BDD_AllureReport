from pytest_bdd import scenarios, given, when, then, parsers

from pages.dashboard_page import DashboardPage
from pages.login_page import LoginPage

scenarios("../features/login.feature")

@given("user launches the zen portal")
def launch_portal(driver):
    pass

@when(parsers.cfparse('User enters valid credentials "{email}" "{password}"'))
def enter_valid_credentials(driver, email, password):
    login = LoginPage(driver)
    login.enter_email(email)
    login.enter_password(password)


@when(parsers.cfparse('User enters invalid credentials "{email}" "{password}"'))
def enter_invalid_credentials(driver, email, password):
    login = LoginPage(driver)
    login.enter_email(email)
    login.enter_password(password)


@when("User clicks on login button")
def click_login(driver):
    login = LoginPage(driver)
    login.click_submit_button()


@then("User should be navigated to dashboard")
def verify_dashboard(driver):
    dashboard = DashboardPage(driver)
    dashboard.close_popup_if_present()
    assert dashboard.is_dashboard_displayed()

@then("User logs out from the portal")
def logout(driver):
    dashboard = DashboardPage(driver)
    dashboard.logout()

@then("Error message should be displayed")
def verify_error(driver):
    login = LoginPage(driver)
    # Adjust assertion according to your actual page
    assert login.get_email_error_message() != ""
    assert login.get_password_error_message() != ""


@then("Username, Password and Login button should be visible")
def validate_elements(driver):
    login = LoginPage(driver)
    assert login.is_visible(login.EMAIL_BOX)
    assert login.is_visible(login.PASSWORD_BOX)
    assert login.is_visible(login.SUBMIT_BUTTON)