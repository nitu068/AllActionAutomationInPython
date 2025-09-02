from selenium import webdriver
import pytest

@pytest.fixture(params=["chrome", "firefox"])
def setup(request):
    browser = request.param
    if browser=='chrome':
        driver=webdriver.Chrome()
        driver.maximize_window()
        print("launching chrome brwoser")
    elif browser=='firefox':
        driver = webdriver.Firefox()
        driver.maximize_window()
        print("launching Firefox brwoser")
    else:
        driver = webdriver.Ie()
        driver.maximize_window()
    return driver

def pytest_addoption(parser):
    parser.addoption("--browser")

@pytest.fixture()
def browser(request):   ## this will return the  browser value to setup method
    return request.config.getoption("--browser")

## it is hook for adding environment info to HTML Report
def pytest_configure(config):
     config._metadata = {
         "Tester": "Nitu",
         "Project Name": "AllActionProject",
         "Module Name": "customers"
     }
@pytest.hookimpl(optionalhook=True)
def pytest_metadata(metadata):
    metadata.pop('JAVA_HOME', None)
    metadata.pop('Plugins', None)
