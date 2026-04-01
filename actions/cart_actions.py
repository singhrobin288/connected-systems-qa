from pages.cart_page import CartPage


class CartActions:
    """Interactions for the SauceDemo cart page."""

    def __init__(self, page):
        self.page = page

    def has_items(self):
        """Check if there are items in the cart."""
        return self.page.locator(CartPage.CART_ITEM).count() > 0

    def proceed_to_checkout(self):
        """Click the checkout button."""
        self.page.click(CartPage.CHECKOUT_BUTTON)
        self.page.wait_for_load_state("domcontentloaded")
