from selenium.webdriver.common.by import By


class RegisterPage:

    def __init__(self, driver):
        self.driver = driver

    my_account_link_text = "My Account"
    my_login_link_text = "Register"
    input_fn_ID ="input-firstname"
    input_ln_NAME="lastname"
    input_email_XPATH="//input[@type='email']"
    input_phone_ID= "input-telephone"
    input_pass_NAME="password"
    input_confirm_pass_NAME="confirm"
    check_box_CSS_SELECTOR="input[type='checkbox']"
    click_continue_xpath="//input[@value='Continue']"
    account_creation_message_xpath="//div[@id='common-success']/div/div[1]/h1"
    warn_message = "//div[@id='account-register']/div[1]"
    fname_validation_XPATH = '//input[@id="input-firstname"]/following-sibling::div'
    email_validation_Xpath = '//input[@id="input-email"]/following-sibling::div'

    def click_on_my_account(self):
        self.driver.find_element(By.LINK_TEXT, self.my_account_link_text).click()

    def click_on_my_register(self):
        self.driver.find_element(By.LINK_TEXT, self.my_login_link_text).click()

    def registration_form_input(self,fname,lname,email,telephone,passw,conpass):
        self.driver.find_element(By.ID,self.input_fn_ID).send_keys(fname)
        self.driver.find_element(By.NAME,self.input_ln_NAME).send_keys(lname)
        self.driver.find_element(By.XPATH,self.input_email_XPATH).send_keys(email)
        self.driver.find_element(By.ID,self.input_phone_ID).send_keys(telephone)
        self.driver.find_element(By.NAME,self.input_pass_NAME).send_keys(passw)
        self.driver.find_element(By.NAME,self.input_confirm_pass_NAME).send_keys(conpass)
        self.driver.find_element(By.CSS_SELECTOR,self.check_box_CSS_SELECTOR).click()


    def click_continue_button(self):
        self.driver.find_element(By.XPATH,self.click_continue_xpath).click()

    def account_creation_verification(self,expected_msg):
        return self.driver.find_element(By.XPATH,self.account_creation_message_xpath).text.__eq__(expected_msg)

    def registration_form_without_email_input(self,fname,lname,telephone,passw,conpass):
        self.driver.find_element(By.ID,self.input_fn_ID).send_keys(fname)
        self.driver.find_element(By.NAME,self.input_ln_NAME).send_keys(lname)
        self.driver.find_element(By.ID,self.input_phone_ID).send_keys(telephone)
        self.driver.find_element(By.NAME,self.input_pass_NAME).send_keys(passw)
        self.driver.find_element(By.NAME,self.input_confirm_pass_NAME).send_keys(conpass)
        self.driver.find_element(By.CSS_SELECTOR,self.check_box_CSS_SELECTOR).click()

    def email_input(self,email):
        self.driver.find_element(By.XPATH,self.input_email_XPATH).send_keys(email)

    def warning_message(self,expected_msg):

       return self.driver.find_element(By.XPATH,self.warn_message).text.__contains__(expected_msg)


    def warning_message_blank_input(self, fname_msg):
        #self.driver.find_element(By.XPATH,self.warn_message).text.__contains__(expected_msg)
       return self.driver.find_element(By.XPATH,self.fname_validation_XPATH).text.__contains__(fname_msg)
        #self.driver.find_element(By.XPATH,self.email_validation_Xpath).text.__contains__(email_msg)


