from pages.login_page import LoginPage
from utils.config import Config


class LoginActions:
    """Interactions for the SauceDemo login page."""

    def __init__(self, page):
        self.page = page

    def navigate(self):
        """Navigate to the SauceDemo login page."""
        self.page.goto(Config.SAUCEDEMO_BASE_URL)
        self.page.wait_for_load_state("domcontentloaded")

    def login(self, username=None, password=None):
        """Log in with credentials from config or custom values."""
        username = username or Config.SAUCEDEMO_USERNAME
        password = password or Config.SAUCEDEMO_PASSWORD

        self.page.fill(LoginPage.USERNAME_INPUT, username)
        self.page.fill(LoginPage.PASSWORD_INPUT, password)
        self.page.click(LoginPage.LOGIN_BUTTON)
        self.page.wait_for_load_state("domcontentloaded")
