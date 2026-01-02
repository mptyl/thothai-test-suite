import json
import os
import pytest
from playwright.sync_api import sync_playwright, expect

CONFIG_PATH = "config/settings.json"
SECRETS_PATH = "config/secrets.json"

def load_json(path):
    with open(path, "r") as f:
        return json.load(f)

@pytest.fixture(scope="session")
def config():
    return load_json(CONFIG_PATH)

@pytest.fixture(scope="session")
def secrets():
    return load_json(SECRETS_PATH)

@pytest.fixture(scope="session")
def scenarios_data():
    return load_json("data/scenarios.json")

def perform_login(browser, base_url, secrets, storage_path, timeout=10000):
    """
    Performs the actual login via UI and saves the state.
    ADAPT THIS FUNCTION to match your specific app's login form.
    """
    context = browser.new_context(base_url=base_url)
    context.set_default_timeout(timeout)
    context.set_default_navigation_timeout(timeout)
    page = context.new_page()
    # Navigate to login with next=/ parameter to redirect to home page after login
    page.goto("/accounts/login/?next=/")
    page.screenshot(path="screenshots/01_login_page.png")
    print("[Login] Screenshot: 01_login_page.png")
    
    # --- ADJUST SELECTORS HERE BASED ON YOUR APP ---
    # Example generic selectors:
    username = secrets["system_user"]["username"]
    password = secrets["system_user"]["password"]

    # Debug print
    print(f"\n[Login] Logging in as {username}...")

    # Fill form with correct selectors for the Django login page
    page.get_by_role("textbox", name="Username").fill(username)
    page.get_by_role("textbox", name="Password").fill(password)
    page.screenshot(path="screenshots/02_form_filled.png")
    print("[Login] Screenshot: 02_form_filled.png")
    
    page.get_by_role("button", name="Log In").click()
    page.screenshot(path="screenshots/03_after_click.png")
    print("[Login] Screenshot: 03_after_click.png")

    # Wait for navigation away from login page
    # Give it a moment to redirect after clicking login
    page.wait_for_load_state("networkidle")
    page.screenshot(path="screenshots/04_after_redirect.png")
    print("[Login] Screenshot: 04_after_redirect.png")
    
    # Verify we're no longer on the login page
    current_url = page.url
    if "login" in current_url.lower():
        print(f"[Login] ⚠ Warning: Still on login page after submit. URL: {current_url}")
        print("[Login] This might indicate login failed or credentials are incorrect.")
        page.screenshot(path="screenshots/04_login_failed.png")
    else:
        print(f"[Login] ✓ Login successful! Redirected to: {current_url}")
    
    # No need to navigate manually anymore - Django should redirect to / thanks to next parameter
    page.screenshot(path="screenshots/04_final_page.png")
    print("[Login] Screenshot: 04_final_page.png")
        
    context.storage_state(path=storage_path)
    print(f"[Login] Saved storage state to {storage_path}")
    page.close()
    context.close()

@pytest.fixture(scope="session")
def auth_context(browser, config, secrets):
    """
    Ensures a valid login state exists.
    1. Checks if state.json exists.
    2. Optional: Validates it by visiting a protected page.
    3. If invalid/missing, logs in and saves state.
    """
    storage_path = config.get("storage_state_path", "state.json")
    base_url = config.get("base_url")

    # 1. Check if state exists
    timeout = config.get("default_timeout", 10000)
    if not os.path.exists(storage_path):
        print("\n[Auth] No state file found. Logging in...")
        perform_login(browser, base_url, secrets, storage_path, timeout)
    
    # 2. Load context with timeout settings
    context = browser.new_context(
        storage_state=storage_path,
        base_url=base_url
    )
    context.set_default_timeout(timeout)
    context.set_default_navigation_timeout(timeout)
    
    # 3. Validate that the session is still active
    # Try to access the home page - if redirected to login, the session has expired
    print("[Auth] Validating session state...")
    page = context.new_page()
    page.goto("/")
    
    # Check if we got redirected to the login page
    if "login" in page.url.lower():
        print("[Auth] ⚠ Session expired. Re-authenticating...")
        page.close()
        context.close()
        
        # Re-login and save new state
        perform_login(browser, base_url, secrets, storage_path, timeout)
        
        # Recreate context with fresh state
        context = browser.new_context(
            storage_state=storage_path,
            base_url=base_url
        )
        context.set_default_timeout(timeout)
        context.set_default_navigation_timeout(timeout)
        print("[Auth] ✓ Session renewed successfully")
    else:
        print("[Auth] ✓ Session is valid")
        page.close()

    yield context
    context.close()

@pytest.fixture
def page(auth_context):
    """
    Overrides the default 'page' fixture to use the authenticated context.
    """
    page = auth_context.new_page()
    yield page
    page.close()
