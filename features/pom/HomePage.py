from selenium.webdriver.common.by import By


class HomePage:

    def __init__(self,driver):
        self.driver = driver

    my_account_link_text = "My Account"
    my_login_link_text = "Login"
    my_register_link_text="Register"

    def click_on_my_account(self):
        self.driver.find_element(By.LINK_TEXT,self.my_account_link_text).click()

    def click_on_login(self):
        self.driver.find_element(By.LINK_TEXT,self.my_login_link_text).click()

    def verify_Home_page_title(self):
        return self.driver.title

    def click_on_register(self):
        self.driver.find_element(By.LINK_TEXT, self.my_register_link_text).click()