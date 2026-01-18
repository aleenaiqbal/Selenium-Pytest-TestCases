import time


from selenium.webdriver.chrome.webdriver import WebDriver
from selenium.webdriver.common.by import By
import pytest_check as check


class TestLogin:
    driver: WebDriver


    def test_BlankField(self):

        self.driver.find_element(By.XPATH, "//input[@id='login-button']").click()


        Username = self.driver.find_element(By.CLASS_NAME, "error-message-container").text
        print(Username)
        print(Username)



        assert Username == "Epic sadface: Username is required", 'assertion failed'


    def test_PasswordValidation(self):

        self.driver.find_element(By.XPATH, "//input[@id='user-name']").send_keys("standard_user")
        self.driver.find_element(By.XPATH, "//input[@id='login-button']").click()


        val2 = self.driver.find_element(By.CLASS_NAME, "error-message-container").text
        print(val2)

        assert val2 == "Epic sadface: Password is required", 'assertion failed'
        self.driver.refresh()


    def test_UsernameValidation(self):

        self.driver.find_element(By.XPATH, "//input[@id='password']").send_keys("secret_sauce")
        self.driver.find_element(By.XPATH, "//input[@id='login-button']").click()

        val3 = self.driver.find_element(By.CLASS_NAME, "error-message-container").text

        assert val3 == "Epic sadface: Username is required", 'assertion failed'
        self.driver.refresh()

    def test_IncorrectUsername(self):
        # Testcase: 5 Correct username and incorrect password

        self.driver.find_element(By.XPATH, "//input[@id='user-name']").send_keys("standard_user")
        self.driver.find_element(By.XPATH, "//input[@id='password']").send_keys("hello")
        self.driver.find_element(By.XPATH, "//input[@id='login-button']").click()
        time.sleep(3)

        val4 = self.driver.find_element(By.CLASS_NAME, "error-message-container").text
        print(val4)

        assert val4 == "Epic sadface: Username and password do not match any user in this service", 'assertion failed'
        self.driver.refresh()

    def test_LoginSuccessfully(self):
        # Testcase: 6 Login successfully

        self.driver.find_element(By.CSS_SELECTOR, "[placeholder=Username]").send_keys("standard_user")
        self.driver.find_element(By.CSS_SELECTOR, "[placeholder=Password]").send_keys("secret_sauce")
        self.driver.find_element(By.CSS_SELECTOR, '#login-button').click()

    def test_soft_asserts(self):
        check.equal(1+1, 2)
        check.is_true(3>5,"3 is not greater than 5")
        check.is_in("a","hello")










