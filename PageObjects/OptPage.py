from selenium.webdriver.common.by import By


class OtpPage:

    def __init__(self, driver):
        self.driver=driver

    verifyotp_loactor = (By.XPATH,"//button[text()='Verify']" )


    def otp_verify(self):
        return self.driver.find_element(*OtpPage.verifyotp_loactor)
