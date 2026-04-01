from behave import given, when, then
from utils.api_client import PetstoreClient
from actions.login_actions import LoginActions
from actions.inventory_actions import InventoryActions
from actions.cart_actions import CartActions
from actions.checkout_actions import CheckoutActions

# Note: API and UI steps are kept in one file for this assessment since there is
# only one feature and one scenario. In a production project with multiple features,
# I would split these into separate files (e.g. api_steps.py, ui_steps.py).


# API Steps

@given("a new pet is created in the Inventory System via the API")
def step_create_pet(context):
    """Create a pet via the Petstore API and store the response in context."""
    client = PetstoreClient()
    context.pet = client.create_pet()
    context.pet_id = context.pet["id"]
    context.pet_name = context.pet["name"]

    print(f"Created pet - ID: {context.pet_id}, Name: {context.pet_name}")


@given("the pet data is verified in the Inventory System")
def step_verify_pet(context):
    """Verify the pet was successfully created by fetching it back."""
    client = PetstoreClient()
    retrieved_pet = client.get_pet(context.pet_id)

    assert retrieved_pet["id"] == context.pet_id, (
        f"Expected pet ID {context.pet_id}, got {retrieved_pet['id']}"
    )
    assert retrieved_pet["name"] == context.pet_name, (
        f"Expected pet name '{context.pet_name}', got '{retrieved_pet['name']}'"
    )

    print(f"Verified pet - ID: {retrieved_pet['id']}, Name: {retrieved_pet['name']}")


# UI Steps

@when("I log into the Storefront")
def step_login(context):
    """Navigate to SauceDemo and log in."""
    login = LoginActions(context.page)
    login.navigate()
    login.login()

    # Verify login was successful
    context.inventory = InventoryActions(context.page)
    assert context.inventory.is_displayed(), "Login failed - inventory page not displayed"


@when("I add an item to the cart")
def step_add_to_cart(context):
    """Add an item to the shopping cart."""
    context.inventory.add_first_item_to_cart()

    assert context.inventory.get_cart_count() == 1, (
        "Expected 1 item in cart after adding"
    )


@when("I proceed to checkout")
def step_go_to_checkout(context):
    """Navigate from cart to checkout."""
    context.inventory.go_to_cart()

    cart = CartActions(context.page)
    assert cart.has_items(), "Cart is empty - cannot proceed to checkout"

    cart.proceed_to_checkout()


@when("I complete the checkout using the pet data from the API")
def step_complete_checkout(context):
    """
    Fill in the checkout form using dynamic data from the API response.
    - First name: pet name from the API
    - Last name: pet category name from the API
    - Postal code: pet ID from the API (converted to string)
    No hardcoded data is used here.
    """
    context.checkout = CheckoutActions(context.page)

    # All checkout data comes from the API response
    first_name = context.pet_name
    last_name = context.pet.get("category", {}).get("name", "TestCategory")
    postal_code = str(context.pet_id)

    print(f"Checkout data - First: {first_name}, Last: {last_name}, Zip: {postal_code}")

    context.checkout.fill_checkout_form(first_name, last_name, postal_code)
    context.checkout.finish_checkout()


@then("the order should be confirmed successfully")
def step_verify_order(context):
    """Verify the checkout completed with a success message."""
    confirmation = context.checkout.get_confirmation_message()

    assert confirmation is not None, "No confirmation message found"
    assert "Thank you for your order" in confirmation, (
        f"Expected success message, got: '{confirmation}'"
    )

    print(f"Order confirmed: {confirmation}")
