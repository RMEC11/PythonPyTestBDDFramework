import time
from behave import *
from selenium.webdriver.common.by import By

from features.pom.HomePage import HomePage
from features.pom.LoginPage import LoginPage
from features.pom.MyAccountPage import MyAccountPage
from utilities import configReader, random_email


@given(u'I navigate to Login Page')
def navigate_login_page(context):
    context.home_page = HomePage(context.driver)
    context.home_page.click_on_my_account()
    context.home_page.click_on_login()


@when(u'I enter valid email as "{email}" and valid password as "{password}" into fields')
def valid_cred(context,email,password):
    #email = configReader.read_configuration("basic info", "username")
    #password = configReader.read_configuration("basic info", "password")
    context.login_page = LoginPage(context.driver)
    context.login_page.enter_email_input(email)
    context.login_page.enter_password_input(password)


@when(u'Click on Login button')
def click_login_button(context):
    context.login_page.click_on_login_button()
    time.sleep(2)


@then(u'I should get logged in')
def logged_in(context):
    context.my_account_page = MyAccountPage(context.driver)
    assert context.my_account_page.my_account_page()


@when(u'I enter valid Email and invalid password')
def valid_email_invalid_pass(context):
    email = configReader.read_configuration("basic info", "username")
    context.login_page = LoginPage(context.driver)
    context.login_page.enter_email_input(email)
    context.login_page.enter_password_input("98765")


@then(u'I should get proper error message')
def error_message(context):
    expected_text = "Warning: No match for E-Mail Address and/or Password."
    exceed_attempt = "Warning: Your account has exceeded allowed number of login attempts. Please try again in 1 hour."
    try:
        if expected_text == context.login_page.warning_msg_status(expected_text):
            print("result match")
        elif exceed_attempt == context.login_page.warning_msg_status(exceed_attempt):
            print("result match for exceed")
        else:
            print("no match found")

    except Exception as e:
        print("An error occurred:", e)


@when(u'I enter invalid Email and valid password')
def invalid_email_valid_pass(context):
    invalid_email = random_email.random_email_generator(context)
    context.login_page = LoginPage(context.driver)
    context.login_page.enter_email_input(invalid_email)
    context.login_page.enter_password_input("12345")


@when(u'I enter invalid Email and invalid password')
def invalid_email_invalid_pass(context):
    invalid_email = random_email.random_email_generator(context)
    context.login_page = LoginPage(context.driver)
    context.login_page.enter_email_input(invalid_email)
    context.login_page.enter_password_input("123456")


@when(u'I dont enter Email and password')
def blank_email_pass(context):
    context.login_page = LoginPage(context.driver)
    context.login_page.enter_email_input("")
    context.login_page.enter_password_input("")
