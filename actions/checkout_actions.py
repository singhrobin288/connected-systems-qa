from pages.checkout_page import CheckoutPage


class CheckoutActions:
    """Interactions for the SauceDemo checkout pages."""

    def __init__(self, page):
        self.page = page

    def fill_checkout_form(self, first_name, last_name, postal_code):
        """Fill in the checkout form with dynamic data from the API."""
        self.page.fill(CheckoutPage.FIRST_NAME_INPUT, str(first_name))
        self.page.fill(CheckoutPage.LAST_NAME_INPUT, str(last_name))
        self.page.fill(CheckoutPage.POSTAL_CODE_INPUT, str(postal_code))
        self.page.click(CheckoutPage.CONTINUE_BUTTON)
        self.page.wait_for_load_state("domcontentloaded")

    def finish_checkout(self):
        """Click the finish button to complete the order."""
        self.page.click(CheckoutPage.FINISH_BUTTON)
        self.page.wait_for_load_state("domcontentloaded")

    def get_confirmation_message(self):
        """Get the order confirmation header text."""
        return self.page.locator(CheckoutPage.COMPLETE_HEADER).text_content()
