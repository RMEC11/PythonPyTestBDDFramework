from behave import given, when, then


@given('Enter another set of invalid credentials for logout')
def enter_another_invalid_credentials(context):
    print("user clicked on Login button")


@when("Clicked for Logout")
def click_for_logout(context):
    print("user clicked on Login button")


@then("Successfully logged out")
def successfully_log_out(context):
    print("user login  successfully")
