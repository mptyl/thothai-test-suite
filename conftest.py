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

def perform_login(browser, base_url, secrets, storage_path):
    """
    Performs the actual login via UI and saves the state.
    ADAPT THIS FUNCTION to match your specific app's login form.
    """
    page = browser.new_page()
    page.goto(f"{base_url}/login")
    
    # --- ADJUST SELECTORS HERE BASED ON YOUR APP ---
    # Example generic selectors:
    username = secrets["system_user"]["username"]
    password = secrets["system_user"]["password"]

    # Debug print
    print(f"\n[Login] Logging in as {username}...")

    # Fill form (Update these selectors after inspecting your app)
    # Using generic guesses for now
    try:
        page.get_by_label("Username").fill(username)
        page.get_by_label("Password").fill(password)
        page.get_by_role("button", name="Log in").click()
    except Exception as e:
        # Fallback if labels don't match, try common placeholders or names
        print(f"[Login] Standard selectors failed, trying generic inputs. Error: {e}")
        page.locator("input[name='username']").fill(username)
        page.locator("input[name='password']").fill(password)
        page.locator("button[type='submit']").click()

    # Wait for navigation or a specific element that confirms login
    # e.g., wait for the dashboard URL or a logout button
    try:
        page.wait_for_url("**/dashboard", timeout=5000)
    except:
        print("[Login] Warning: Did not reach /dashboard, assuming login might still be successful or redirected elsewhere.")
        
    context = page.context
    context.storage_state(path=storage_path)
    print(f"[Login] Saved storage state to {storage_path}")
    page.close()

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
    if not os.path.exists(storage_path):
        print("\n[Auth] No state file found. Logging in...")
        perform_login(browser, base_url, secrets, storage_path)
    
    # 2. Load context
    context = browser.new_context(storage_state=storage_path)
    
    # 3. Simple Validation (Optional but recommended)
    # Try to go to a protected page, if redirected to login, the state is stale.
    # For now, we assume if it exists it's valid, or we can add a check here.
    # page = context.new_page()
    # page.goto(base_url)
    # if "login" in page.url:
    #     print("[Auth] State expired. Re-logging...")
    #     context.close()
    #     perform_login(browser, base_url, secrets, storage_path)
    #     context = browser.new_context(storage_state=storage_path)
    # page.close()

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
