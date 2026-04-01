from pages.inventory_page import InventoryPage


class InventoryActions:
    """Interactions for the SauceDemo inventory page."""

    def __init__(self, page):
        self.page = page

    def is_displayed(self):
        """Check if the inventory page has loaded."""
        return self.page.locator(InventoryPage.INVENTORY_ITEM).first.is_visible()

    def add_first_item_to_cart(self):
        """Add the Sauce Labs Backpack to the cart."""
        self.page.click(InventoryPage.ADD_TO_CART_BACKPACK)

    def get_cart_count(self):
        """Get the number of items shown in the cart badge."""
        badge = self.page.locator(InventoryPage.CART_BADGE)
        if badge.is_visible():
            return int(badge.text_content())
        return 0

    def go_to_cart(self):
        """Click the cart icon to go to the cart page."""
        self.page.click(InventoryPage.CART_LINK)
        self.page.wait_for_load_state("domcontentloaded")
