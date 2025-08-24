from selenium.webdriver.common.by import By


class Forgotpassword:

    def __init__(self, driver):
        self.driver =driver

    username_locator=(By.XPATH, "(//input[@type='text'])[1]")
    mobilenumber_locator=(By.XPATH, "(//input[@type='text'])[2]")
    submit_locator= (By.XPATH, "//button[text()='Submit']")
    backtologin_locator= (By.XPATH, '//button[text()="Back to Log in"]')

    def username(self):
        return self.driver.find_element(*Forgotpassword.username_locator)

    def mobilenumber(self):
        return self.driver.find_element(*Forgotpassword.mobilenumber_locator)

    def submit(self):
        return self.driver.find_element(*Forgotpassword.submit_locator)

    def backtologin(self):
        return self.driver.find_element(*Forgotpassword.backtologin_locator)

