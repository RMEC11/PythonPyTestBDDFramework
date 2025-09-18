from selenium.webdriver.common.by import By


class SearchPage:

    def __init__(self, driver):
        self.driver = driver

    Search_box_input_name = "search"
    search_button_xpath="//button[@class='btn btn-default btn-lg']"
    search_result_link_text="HP LP3065"
    not_found_search_message_xpath="//p[contains(text(),'There is no product that matches the search criteria.')]"



    def valid_prod_name_input(self, product_name):
        self.driver.find_element(By.NAME, self.Search_box_input_name).send_keys(product_name)

    def search_button_click(self):
        self.driver.find_element(By.XPATH,self.search_button_xpath).click()

    def search_result_confirmation(self,expected_txt):
       return self.driver.find_element(By.LINK_TEXT,self.search_result_link_text).text.__contains__(expected_txt)

    def search_result_not_fond_message(self, expected_msg):
       return self.driver.find_element(By.XPATH,self.not_found_search_message_xpath).text.__contains__(expected_msg)


