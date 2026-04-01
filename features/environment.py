from playwright.sync_api import sync_playwright
from utils.config import Config


def before_scenario(context, scenario):
    """Launch the browser before each scenario."""
    context.playwright = sync_playwright().start()
    context.browser = context.playwright.chromium.launch(headless=Config.HEADLESS)
    context.page = context.browser.new_page()


def after_scenario(context, scenario):
    """Close the browser after each scenario."""
    if hasattr(context, "page"):
        context.page.close()
    if hasattr(context, "browser"):
        context.browser.close()
    if hasattr(context, "playwright"):
        context.playwright.stop()
