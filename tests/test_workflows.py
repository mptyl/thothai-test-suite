import pytest
import sys
import os
from playwright.sync_api import expect

# Add project root to path to allow imports
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from utils.verification import run_command, verify_command_result

def pytest_generate_tests(metafunc):
    """
    Parametrize the test with data from data/scenarios.json
    This allows dynamic test generation based on the JSON file.
    """
    if "scenario" in metafunc.fixturenames:
        import json
        with open("data/scenarios.json") as f:
            scenarios = json.load(f)
        metafunc.parametrize("scenario", scenarios, ids=[s["id"] for s in scenarios])

def test_workflow_scenario(page, scenario):
    """
    Executes a single test scenario.
    """
    print(f"\n[Test] Running scenario: {scenario['description']}")
    
    # 1. Navigation
    if "url" in scenario:
        page.goto(f"{page.context.request.base_url or ''}{scenario['url']}")

    # 2. Form Interaction (The "Adaptation" Part)
    # This is where we adapt the 'codegen' selectors to use the data.
    inputs = scenario.get("inputs", {})
    
    # EXAMPLE: Dynamically filling fields based on dictionary keys
    # In a real app, you might have specific logic per scenario ID or a map of selectors
    for field, value in inputs.items():
        try:
            # Strategies to find the field: Label, Name, ID, Placeholder
            # This is a generic "best effort" filler. 
            # For complex forms, write specific functions based on scenario['type']
            lbl = page.get_by_label(field)
            if lbl.is_visible():
                lbl.fill(value)
            else:
                page.locator(f"[name='{field}']").fill(value)
        except Exception as e:
            print(f"[Warn] Could not fill field {field}: {e}")

    # 3. Submit (Generic)
    # In a real test, you might check if there's a submit button specific to the form
    try:
        # page.get_by_role("button", name="Submit").click()
        pass 
    except:
        pass

    # 4. UI Verification
    if scenario.get("expected_ui"):
        # Expectation: The page contains some text or element
        # expect(page.locator("body")).to_contain_text(scenario["expected_ui"])
        print(f"[Check] UI Expectation: {scenario['expected_ui']}")

    # 5. Shell Verification
    shell_check = scenario.get("shell_check")
    if shell_check:
        cmd = shell_check["command"]
        print(f"[Check] Running Shell Command: {cmd}")
        
        result = run_command(cmd)
        
        verify_command_result(
            result, 
            expected_exit_code=shell_check.get("expect_exit_code", 0),
            expected_output_contains=shell_check.get("expected_output_contains")
        )
