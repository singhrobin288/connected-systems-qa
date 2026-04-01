# Connected Systems QA - Task 2

## Overview

This project automates a cross-system test scenario using **Python**, **Behave**, and **Playwright**. It creates data via the Petstore API and uses that data to drive a checkout flow on SauceDemo - no hardcoded data in the UI test.

## How to Run

```bash
pip install -r requirements.txt
playwright install chromium
behave
```

## How It Works

1. A pet is created via the Petstore API (POST /pet)
2. The API response (pet name, ID, category) is stored in Behave's `context`
3. The test logs into SauceDemo, adds an item to the cart, and checks out
4. The checkout form is filled using the API data - pet name as first name, category as last name, pet ID as postal code
5. The test verifies the order confirmation page

## Project Structure

- **pages/** - element locators only (selectors for each page)
- **actions/** - page interactions (click, fill, navigate)
- **features/** - Gherkin scenario, step definitions, and Behave hooks
- **utils/** - API client with retry logic and centralised config

## Notes

- The API client has retry logic with exponential backoff to handle the flakiness of the public Petstore sandbox
- URLs and credentials are stored in `.env` and loaded via `python-dotenv`
- API and UI steps are in one file since there's only one scenario - in a larger project I would split them into separate step files