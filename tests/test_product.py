from pages.login_page import LoginPage
from pages.products_page import ProductPage

def test_product1(driver):
    login_page = LoginPage(driver)
    driver.get("https://www.saucedemo.com/")
    login_page.login("standard_user", "secret_sauce")
    products_page = ProductPage(driver)
    products_page.product1_details()
    expected_product1text = "Sauce Labs Backpack"
    assert expected_product1text in driver.page_source, f"Text '{expected_product1text}' not found in page."

def test_product2(driver):
    login_page = LoginPage(driver)
    driver.get("https://www.saucedemo.com/")
    login_page.login("standard_user", "secret_sauce")
    products_page = ProductPage(driver)
    products_page.product2_details()
    expected_product2text = "Sauce Labs Bike Light"
    assert expected_product2text in driver.page_source, f"Text '{expected_product2text}' not found in page."
