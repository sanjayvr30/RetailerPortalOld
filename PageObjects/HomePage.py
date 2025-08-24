from selenium.webdriver.common.by import By


class HomePage:

    def __init__(self, driver):
        self.driver =driver
    walletbalance_locator=(By.XPATH, '//p[@class="wallet-balance-text mt-3 flex font-bold"]')
    msisdn_loactor=(By.XPATH, "//input[@name='customerMobNumber']")
    proceed_loactor = (By.XPATH, "//button[text()='Proceed']" )
    offers_locator=(By.XPATH,'//div[@class="retailer-offer-card max-w-full rounded-2xl overflow-hidden md:mt-4 m-4  bg-custum-orange-502 md:m-0"]')
    forgotpassword_locator= (By.XPATH, '//p[text()="Forgot Password"]')


    def wallet_balance(self):
        return self.driver.find_element(*HomePage.walletbalance_locator)


    def entermsisdn(self):
        return self.driver.find_element(*HomePage.msisdn_loactor)


    def proceed(self):
        return self.driver.find_element(*HomePage.proceed_loactor)


    def offers(self):
        return self.driver.find_elements(*HomePage.offers_locator)





