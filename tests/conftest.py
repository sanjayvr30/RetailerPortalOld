import pytest
from selenium import webdriver


def pytest_addoption(parser):
    parser.addoption(
        "--browser", action="store", default="chrome")


@pytest.fixture(scope="class")
def invoke_retailer(request):
    # chromeoption= webdriver.ChromeOptions()
    # chromeoption.add_argument("--headless")
    # options = chromeoption
    # options = chromeoption
    browser_name= request.config.getoption("browser")
    driver = request.cls.driver
    if browser_name =="chrome":
        driver = webdriver.Chrome()
        driver.get("https://domo-eload-uat.m1.com.sg/login")
        driver.maximize_window()
    elif browser_name == "firefox":
        driver = webdriver.Firefox()
        driver.get("https://domo-eload-uat.m1.com.sg/login")
        driver.maximize_window()
    elif browser_name == "edge":
        driver = webdriver.Edge()
        driver.get("https://domo-eload-uat.m1.com.sg/login")
        driver.maximize_window()
    yield driver
    driver.close()

