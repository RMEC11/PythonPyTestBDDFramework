from datetime import datetime


def random_email_generator(self):
    timestamp = datetime.now().strftime("%Y_%m_%d_%H_%M_%S")
    invalid_mail = "rmec" + timestamp + "@gmail.com"
    return invalid_mail

