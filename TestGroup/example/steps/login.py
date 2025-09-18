from behave import given, when, then
import logging as logger


@given("User enter valid cred")
def user_enter_valid_cred(context):
    print("user enter correct credentials")
    logger.info("")
    logger.info("INFO")
    logger.info("INFO")
    logger.info("INFO")
    logger.debug("DEBUG")


@when("Clicked on Login")
def Clicked_on_Login(context):
    print("user clicked on Login button")
    logger.info("INFO")
    logger.debug("DEBUG")


@then("User succeessfully logged in")
def User_succeessfully_logged_in(context):
    print("user login  successfully")
    logger.info("INFO")
    logger.debug("DEBUG")


@given("User enter Invalid cred")
def invalid_user_cred(context):
    print("Invilid User Details")
    assert 1==2, "1 is not equals to 2"


@then("User gets error message")
def user_error_message(context):
    print("Error Message for User")


