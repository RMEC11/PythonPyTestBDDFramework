import time
from datetime import datetime
from pydoc import browse

import allure
from allure_commons.model2 import Attachment
from allure_commons.types import AttachmentType
from selenium import webdriver

from utilities import configReader


def before_scenario(context, driver):
    print("Execute Before Scenario")
    browser_name=configReader.read_configuration("basic info","browser")
    if browser_name.__eq__("Chrome"):
        context.driver = webdriver.Chrome()
    elif browser_name.__eq__("Edge"):
        context.driver=webdriver.Edge()
    elif browser_name == "Firefox":
        context.driver=webdriver.Firefox()
    else:
        print("No browser found")
    context.driver.maximize_window()
    context.driver.get(configReader.read_configuration("basic info", "url"))

def after_scenario(context, driver):
    print("Execute After Scenario")
    context.driver.quit()

def after_step(context, step):
    time_stamp= datetime.now().strftime("%Y_%m_%d_%H_%M_%S")
    if step.status =='failed':
        allure.attach(context.driver.get_screenshot_as_png()
                      ,name='failed_screenshot'+time_stamp
                      ,attachment_type=AttachmentType.PNG)
