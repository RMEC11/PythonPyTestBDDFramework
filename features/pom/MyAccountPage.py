from webdriver_manager.core import driver


class MyAccountPage:

    def __init__(self,driver):
        self.driver =driver

    def my_account_page(self):
        title = self.driver.title
        return title
