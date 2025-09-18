import time
from datetime import datetime

from behave import *
from selenium.webdriver.common.by import By

from features.pom.HomePage import HomePage
from features.pom.RegisterPage import RegisterPage
from utilities import random_email


@given(u'I navigate to register page')
def navigate_register_page(context):
    context.home_page = HomePage(context.driver)
    context.home_page.click_on_my_account()
    context.home_page.click_on_register()


@when(u'I entered mandatory fields')
def mandatory_fields(context):
    email = random_email.random_email_generator(context)
    context.register_page = RegisterPage(context.driver)
    for data in context.table:
        context.register_page.registration_form_input(data["fname"], data["lname"],email,data["telephone"],data["password"],data["password"])
    time.sleep(2)


@when(u'I clicked on Continue button')
def continue_button(context):
    context.register_page = RegisterPage(context.driver)
    context.register_page.click_continue_button()
    time.sleep(2)


@then(u'Account should get created')
def account_creation(context):
    expected_text = "Your Account Has Been Created!"
    context.register_page = RegisterPage(context.driver)
    assert expected_text in context.driver.title, "Title is not matched"
    assert context.register_page.account_creation_verification(expected_text)


@when(u'I entered all fields')
def all_fields(context):
    email = random_email.random_email_generator(context)
    context.register_page = RegisterPage(context.driver)
    context.register_page.registration_form_input("RMEC", "2025", email, "1234567890", "12345", "12345")
    time.sleep(2)


@when(u'I entered all fields except email')
def registration_form_without_email_input(context):
    email = random_email.random_email_generator(context)
    context.register_page = RegisterPage(context.driver)
    context.register_page.registration_form_without_email_input("RMEC", "2025", "1234567890", "12345", "12345")
    time.sleep(2)


@when(u'I entered already exists emails')
def already_exists_email(context):
    context.register_page = RegisterPage(context.driver)
    context.register_page.email_input("amotooriapril2023@gmail.com")
    time.sleep(1)


@then(u'I should get proper message for existed email')
def proper_message(context):
    expected_output = "Warning: E-Mail Address is already registered!"
    context.register_page = RegisterPage(context.driver)
    # Acc_out = context.driver.find_element(By.XPATH, "//div[@id='account-register']/div[1]").text
    # print(f"Accutal Output:- {Acc_out}")
    assert context.register_page.warning_message(expected_output)
    time.sleep(1)


@when(u'I dont entered any mandatory fields')
def blank_mandatory_fields(context):
    context.register_page = RegisterPage(context.driver)
    context.register_page.registration_form_input("", "", "", "", "", "")
    time.sleep(2)


@then("I should get proper error message for blank fields")
def blank_email_message(context):
    expected_output = "Warning: You must agree to the Privacy Policy!"
    first_name_valid_msg = "First Name must be between 1 and 32 characters!"
    email_valid_msg = "E-Mail Address does not appear to be valid!"
    context.register_page = RegisterPage(context.driver)
    #assert context.register_page.warning_message_blank_input(expected_output)
    assert context.register_page.warning_message_blank_input(first_name_valid_msg)
    #assert context.register_page.warning_message_blank_input(email_valid_msg)
    time.sleep(1)
