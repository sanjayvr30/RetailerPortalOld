import time

from selenium.webdriver.common.by import By

from PageObjects.HomePage import HomePage
from PageObjects.LoginPage import Login
from PageObjects.OptPage import OtpPage
from PageObjects.OrderconformationPage import OrderConfromation
from Utilities.BaseClass import Baseclass
from selenium.common.exceptions import NoSuchElementException


class Test_Addsubscriptions(Baseclass):

    def test_Retailerspecial(self):
        time.sleep(3)
        logs=self.logging()
        logs.info("Entering username")
        self.exp_wait("//input[@name='phoneNumber']").send_keys("sanjay_vr1")
        login= Login(self.driver)
        logs.info("Entering password")
        login.password().send_keys("Admin@123456")
        self.exp_wait("//button[normalize-space()='Send OTP']").click()
        for i in range(1, 7):
            self.exp_wait(f'//input[@aria-label="Please enter OTP character {i}"]').send_keys(0)
        otppage=OtpPage(self.driver)
        otppage.otp_verify().click()
        logs.info("Otp entered sucessfully")
        time.sleep(3)
        homepage = HomePage(self.driver)
        balance_text= homepage.wallet_balance().text
        self.driver.save_screenshot(r"C:\Users\sanjay.ravisha.STS\PycharmProjects\ReatilerPortal\Reports\addsubscription\wallet.png")
        initial_balance = float(balance_text.replace("$", "").strip())
        logs.info(f"Initial wallet balance: {initial_balance}")
        homepage.entermsisdn().send_keys("28221799")
        homepage.proceed().click()
        time.sleep(4)
        offers = homepage.offers()
        for offer in offers:
            offer_name = offer.find_element(By.XPATH, "div[2]/div[1]/span[1]").text.strip()
            if offer_name == "$13 Data Only Top Up":
                offer_price_text = offer.find_element(By.XPATH, "div[2]/div[1]/span[2]").text
                offer_price = float(offer_price_text.replace("$", "").strip())
                commsion_text = offer.find_element(By.XPATH, "div[2]/div[2]/span[2]").text
                time.sleep(3)
                offer.find_element(By.XPATH, "div[2]/div[4]/button").click()
                commsion = float(commsion_text.replace("$", "").strip())
                logs.info(f"The offer Name is {offer_name}.")
                logs.info(f"The offer price is: {offer_price}.")
                time.sleep(3)
                self.exp_wait("//button[normalize-space()='Proceed to pay']").click()
                time.sleep(3)
                initial_balance = initial_balance + commsion
                # logs.info(f"commission+ oldbalance: {initial_balance}")
                new_balance = initial_balance - offer_price
                logs.info(f"commission Earned: {commsion}")
                logs.info(f"New balance: {new_balance}")
                assert new_balance == initial_balance - offer_price
                break
        self.exp_wait("//button[text()='Okay']").click()
        confromationpage=OrderConfromation(self.driver)
        sucess_text=confromationpage.confrmation_message().text
        self.driver.save_screenshot(f"C:\\Users\\sanjay.ravisha.STS\\PycharmProjects\\ReatilerPortal\\Reports\\addsubscription\\{offer_name}.png")
        confromationpage.confromation().click()
        logs.info(sucess_text)
        assert sucess_text == "Payment received!"
        self.driver.execute_script("window.scroll(0,0);")
        self.driver.save_screenshot(
            f"C:\\Users\\sanjay.ravisha.STS\\PycharmProjects\\ReatilerPortal\\Reports\\addsubscription\\afterwallet.png")
        time.sleep(5)
        homepage.entermsisdn().send_keys("28221799")
        homepage.proceed().click()
        time.sleep(5)
        self.driver.save_screenshot(
            f"C:\\Users\\sanjay.ravisha.STS\\PycharmProjects\\ReatilerPortal\\Reports\\addsubscription\\lastbrought.png")









