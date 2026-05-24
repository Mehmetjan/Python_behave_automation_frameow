from behave import given, when, then, step
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import time

# Use use_step_matcher to switch to regular expressions
# This is a bulletproof way to fix undefined mapping steps
from behave import use_step_matcher
use_step_matcher("re")

@given(r"I navigate to the Expedia homepage")
def step_impl(context):
    context.driver.get("https://www.expedia.com")
    time.sleep(2)

@when(r'I search for hotels in "([^"]*)"')
def step_impl(context, destination):
    # Click the 'Going to' field
    going_to_btn = WebDriverWait(context.driver, 15).until(
        EC.element_to_be_clickable((By.CSS_SELECTOR, "button[aria-label*='Going to']"))
    )
    going_to_btn.click()
    
    # Locate input field, type destination, and submit
    search_input = WebDriverWait(context.driver, 15).until(
        EC.presence_of_element_located((By.ID, "destination_form_field"))
    )
    search_input.send_keys(destination)
    time.sleep(1)
    search_input.send_keys(Keys.RETURN)
    
    # Click the Search action button
    search_submit = WebDriverWait(context.driver, 15).until(
        EC.element_to_be_clickable((By.ID, "search_button"))
    )
    search_submit.click()

@then(r"Search results should be displayed containing available hotels")
def step_impl(context):
    results_container = WebDriverWait(context.driver, 20).until(
        EC.presence_of_element_located((By.CSS_SELECTOR, "main[role='main']"))
    )
    assert results_container.is_displayed(), "Hotel search results failed to render"