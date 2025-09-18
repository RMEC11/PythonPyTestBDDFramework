from behave import given

@given("I have a new '{item}' in my cart")
def step_impl(context, item):
    print(f"This is : '{item}'")