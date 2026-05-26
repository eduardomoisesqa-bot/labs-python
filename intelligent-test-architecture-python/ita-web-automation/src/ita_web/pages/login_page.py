from ita_web.core.base_page import BasePage


class LoginPage(BasePage):
    EMAIL_INPUT = "[data-testid='email']"
    PASSWORD_INPUT = "[data-testid='senha']"
    LOGIN_BUTTON = "[data-testid='entrar']"

    def fill_email(self, email: str):
        self.fill(self.EMAIL_INPUT, email)

    def fill_password(self, password: str):
        self.fill(self.PASSWORD_INPUT, password)

    def click_login(self):
        self.click(self.LOGIN_BUTTON)