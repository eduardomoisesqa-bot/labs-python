from ita_web.pages.login_page import LoginPage


class LoginFlow:
    def __init__(self, login_page: LoginPage):
        self.login_page = login_page

    def login_as(self, email: str, password: str):
        self.login_page.fill_email(email)
        self.login_page.fill_password(password)
        self.login_page.click_login()