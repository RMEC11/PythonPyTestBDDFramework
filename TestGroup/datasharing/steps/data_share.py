from behave import given, when, then


@given('I find recent orders in database')
def recent_orders(context):
    print("finding oder from database")
    context.order_num = '12345'
    print(f"Found order from database: {context.order_num}")


@when('I issue a refund for the order')
def refund_the_order(context):
    print(f"trying to find issue on order number:-{context.order_num}")


@then('Payment should get processed for the user')
def payemt_process(context):
    print(f"Payemt successfully on order num:-{context.order_num}")


@when('Refund on same order number')
def refund_same_order_num(context,):
    print(f"process for same order number:{context.order_num}")


@then('Refund not success')
def refund_not_sucess(context):
    print(f"Refund not success on:{context.order_num}")
