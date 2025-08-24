from selenium.webdriver.common.by import By


class OrderConfromation:

    def __init__(self, driver):
        self.driver=driver


    confrmation_message_loactor = (By.XPATH, "//p[@class='text-center text-2xl font-bold ']")
    confrmation_loactor = (By.XPATH, "//button[text()='Okay']")

    def confrmation_message(self):
        return  self.driver.find_element(*OrderConfromation.confrmation_message_loactor)

    def confromation(self):
        return self.driver.find_element(*OrderConfromation.confrmation_loactor)
