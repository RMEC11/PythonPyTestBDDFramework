from selenium.webdriver.common.by import By
from webdriver_manager.core import driver


class LoginPage:

    def __init__(self,driver):
        self.driver =driver

    email_name ="email"
    pass_css_selector= "input[type='password']"
    login_button_xpath= "//input[@value='Login']"
    warning_msg="(//div[@class='alert alert-danger alert-dismissible'])[1]"


    def enter_email_input(self,email_txt):
        self.driver.find_element(By.NAME,self.email_name).send_keys(email_txt)

    def enter_password_input(self,pass_txt):
        self.driver.find_element(By.CSS_SELECTOR,self.pass_css_selector).send_keys(pass_txt)

    def click_on_login_button(self):
        self.driver.find_element(By.XPATH,self.login_button_xpath).click()

    def warning_msg_status(self,expect_txt):
       return self.driver.find_element(By.XPATH,self.warning_msg).text.__contains__(expect_txt)




