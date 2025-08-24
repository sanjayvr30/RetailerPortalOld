import inspect
import logging

import pytest
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.wait import WebDriverWait


@pytest.mark.usefixtures("invoke_retailer")
class Baseclass:

    def exp_wait(self, path):
        exp_wait = WebDriverWait(self.driver, 10)
        return exp_wait.until(EC.visibility_of_element_located((By.XPATH, path)))


    def logging(self):
        logername =inspect.stack()[1][3]
        log = logging.getLogger(logername)
        filepath = logging.FileHandler('C:\\Users\\sanjay.ravisha.STS\\Downloads\\logs.log')
        formatter = logging.Formatter("[%(asctime)s]::[%(levelname)s]::[%(name)s]::[%(message)s]")
        filepath.setFormatter(formatter)
        log.addHandler(filepath)
        log.setLevel(logging.INFO)
        return log