import time

from PageObjects.LoginPage import Login
from Utilities.BaseClass import Baseclass
from PageObjects.ForgotPasswordscreen import Forgotpassword


class Test_ForgotPassword(Baseclass):

    def  test_forgotpassword_before_punchin(self):
        time.sleep(3)
        logs = self.logging()
        loginpage=Login(self.driver)
        loginpage.forgotpassword().click()
        forgotpassword_page= Forgotpassword(self.driver)
        forgotpassword_page.username().send_keys("sanjay_vr1")
        forgotpassword_page.mobilenumber().send_keys("56789876")
        time.sleep(5)
        forgotpassword_page.submit().click()
        sucess_message=self.exp_wait("//h3[text()='New Password Sent']").text
        assert sucess_message == "New Password Sent"
        self.driver.save_screenshot(r"C:\Users\sanjay.ravisha.STS\PycharmProjects\ReatilerPortal\Reports\forgotpassword\sucess.png")
        forgotpassword_page.backtologin().click()





