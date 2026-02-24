from pages.login_page import LoginPage

def test_valid_login(driver):
    login_page= LoginPage(driver)
    driver.get("https://www.saucedemo.com/")
    login_page.login("standard_user", "secret_sauce")
    assert "inventory.html" in driver.current_url
    expected_title = "Swag Labs"
    assert driver.title == expected_title, "Title does not match"
