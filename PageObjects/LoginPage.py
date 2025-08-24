from selenium.webdriver.common.by import By

class Login:

    def __init__(self, driver):
        self.driver=driver

    password_loactor=(By.XPATH, "//input[@name='password']")
    forgotpassword_locator = (By.XPATH, '//p[text()="Forgot Password"]')


    def password(self):
        return self.driver.find_element(*Login.password_loactor)


    def forgotpassword(self):
        return self.driver.find_element(*Login.forgotpassword_locator)


