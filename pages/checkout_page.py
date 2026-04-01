class CheckoutPage:
    """Element locators for the SauceDemo checkout pages."""

    # Step one - customer information
    FIRST_NAME_INPUT = "[data-test='firstName']"
    LAST_NAME_INPUT = "[data-test='lastName']"
    POSTAL_CODE_INPUT = "[data-test='postalCode']"
    CONTINUE_BUTTON = "[data-test='continue']"

    # Step two - overview
    FINISH_BUTTON = "[data-test='finish']"

    # Checkout complete
    COMPLETE_HEADER = "[data-test='complete-header']"
