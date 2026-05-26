from playwright.sync_api import Page, expect


class LoginAssertions:
    def __init__(self, page: Page):
        self.page = page

    def should_display_home_page(self):
        expect(self.page).to_have_url("https://front.serverest.dev/home")