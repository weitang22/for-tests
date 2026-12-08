from selenium.webdriver.common.by import By

LOGIN_URL = "https://www.saucedemo.com"


def test_login_success(driver):
    driver.get(LOGIN_URL)
    driver.find_element(By.ID, "user-name").send_keys("standard_user")
    driver.find_element(By.ID, "password").send_keys("secret_sauce")
    driver.find_element(By.ID, "login-button").click()
    assert "Swag Labs" in driver.title


def test_login_wrong_password(driver):
    driver.get(LOGIN_URL)
    driver.find_element(By.ID, "user-name").send_keys("standard_user")
    driver.find_element(By.ID, "password").send_keys("wrong_pass")
    driver.find_element(By.ID, "login-button").click()
    error = driver.find_element(By.CSS_SELECTOR, "h3[data-test='error']")
    assert "do not match" in error.text
