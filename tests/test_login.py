from pages.login_page import LoginPage
from selenium.webdriver.common.by import By

def test_valid_login(setup_browser):

    driver = setup_browser
    driver.get("https://www.saucedemo.com/")

    login = LoginPage(driver)
    login.login("standard_user", "secret_sauce")

    # ASSERT that login is successful
    assert "inventory" in driver.current_url

