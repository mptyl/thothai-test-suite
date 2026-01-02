#!/usr/bin/env python3
"""
Simple script to create state.json for authenticated sessions.
Run this once to generate the authentication state file.
"""
import json
from playwright.sync_api import sync_playwright

# Load configuration
with open("config/settings.json") as f:
    config = json.load(f)

with open("config/secrets.json") as f:
    secrets = json.load(f)

base_url = config["base_url"]
storage_path = config["storage_state_path"]
username = secrets["system_user"]["username"]
password = secrets["system_user"]["password"]

print(f"Creating authentication state for {username}...")

with sync_playwright() as p:
    browser = p.chromium.launch(headless=False)
    context = browser.new_context(base_url=base_url)
    page = context.new_page()
    
    # Navigate to login page
    page.goto("/accounts/login/")
    
    # Fill login form
    page.get_by_role("textbox", name="Username").fill(username)
    page.get_by_role("textbox", name="Password").fill(password)
    page.get_by_role("button", name="Log In").click()
    
    # Wait for successful login (adjust the URL pattern if needed)
    try:
        page.wait_for_url("**/", timeout=5000)
        print("✓ Login successful!")
    except:
        print("⚠ Login might have succeeded, but didn't redirect to expected URL")
    
    # Save the authentication state
    context.storage_state(path=storage_path)
    print(f"✓ Saved authentication state to {storage_path}")
    
    browser.close()

print("\nDone! You can now run your tests with the saved authentication state.")
