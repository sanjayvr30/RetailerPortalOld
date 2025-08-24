import time
from selenium import webdriver

options=webdriver.ChromeOptions()
options.add_argument("--ignore-certificate-errors")
options.add_argument("--headless")
driver = webdriver.Chrome(options=options)
driver.get("https://domo-sso-uat.m1.local/realms/m1/protocol/openid-connect/auth?client_id=account&redirect_uri=https%3A%2F%2Fdomo-sso-uat.m1.local%2Frealms%2Fm1%2Faccount%2Flogin-redirect&state=0%2F4482e5dd-da56-488c-a389-dc154c8e6f36&response_type=code&scope=openid")

time.sleep(3)
