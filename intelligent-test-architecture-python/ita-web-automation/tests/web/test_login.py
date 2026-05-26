import pytest

from ita_web.config.settings import settings
from ita_web.pages.login_page import LoginPage
from ita_web.flows.login_flow import LoginFlow
from ita_web.assertions.login_assertions import LoginAssertions
from ita_web.fixtures.user_fixture import UserFixture


@pytest.mark.web
@pytest.mark.smoke
def test_should_login_successfully(page):
    user = UserFixture.valid_admin_user()

    page.goto(settings.base_url)

    login_page = LoginPage(page)
    login_flow = LoginFlow(login_page)
    login_assertions = LoginAssertions(page)

    login_flow.login_as(user["email"], user["password"])

    login_assertions.should_display_home_page()