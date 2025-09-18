import time

from behave import *
from selenium.webdriver.common.by import By

from features.pom.HomePage import HomePage
from features.pom.SearchPage import SearchPage
from utilities import configReader


@given(u'I got navigate to Home page')
def navigate_home_page(context):
    context.home_page = HomePage(context.driver)
    print(context.home_page.verify_Home_page_title())
    time.sleep(1)


@when(u'Enter valid product name "{product}" into search box')
def valid_product_name(context, product):
    # product_name = product
    val_pro_name = configReader.read_configuration("basic info", "valid_product_name")
    context.search_page = SearchPage(context.driver)
    context.search_page.valid_prod_name_input(val_pro_name)
    time.sleep(1)


@when(u'Click on Search icon')
def click_on_search_icon(context):
    context.search_page = SearchPage(context.driver)
    context.driver.find_element(By.XPATH, "//button[@class='btn btn-default btn-lg']").click()
    time.sleep(2)


@then(u'Valid product should display in search result')
def valid_product_display(context):
    expe_text = "HP LP3065"
    context.search_page = SearchPage(context.driver)
    assert context.search_page.search_result_confirmation(expe_text)


@when(u'Enter invalid product name "{product}" into search box')
def invalid_product_name(context, product):
    inval_pro_name = configReader.read_configuration("basic info", "invalid_product_name")
    context.search_page = SearchPage(context.driver)
    context.search_page.valid_prod_name_input(inval_pro_name)
    time.sleep(1)


@then(u'Proper message display for invalid search result')
def message_invalid_search(context):
    msg = "There is no product that matches the search criteria."
    context.search_page = SearchPage(context.driver)
    assert context.search_page.search_result_not_fond_message(msg)
    # message = context.driver.find_element(By.XPATH,
    #                                       "//p[contains(text(),'There is no product that matches the search criteria.')]").text
    #
    # check_msg = "no product"
    # print(message)
    # assert check_msg in message.lower(), "Product Found when it shouldn't be"be
    time.sleep(1)


@when(u'Enter nothing into search box')
def blank_input_search(context):
    context.search_page = SearchPage(context.driver)
    context.search_page.valid_prod_name_input("")
    time.sleep(1)


@then(u'Proper message display for blank search result')
def message_for_blank_result(context):
    expected_text = "There is not ABC product that matches the search criteria."
    context.search_page = SearchPage(context.driver)
    assert context.search_page.search_result_not_fond_message(expected_text)
    time.sleep(2)
    # (context.driver.find_element(By.XPATH,
    #                              "//p[contains(text(),'There is no product that matches the search criteria.')]").text.__eq__())
    #
    # print("Product not found")



