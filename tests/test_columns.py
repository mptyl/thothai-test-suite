import pytest
import sys
import os
from playwright.sync_api import expect

# Add project root to path to allow imports
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from pages.columns_page import ColumnsPage
from pages.preprocessing_page import PreprocessingPage


class TestColumnsManagement:
    """
    Test suite for Columns management functionality.
    This is the first test in the general test suite.
    """
    
    def test_columns_delete_and_update_workflow(self, page, config):
        """
        Test the complete workflow of deleting all columns and updating them.
        
        This test:
        1. Navigates to the Columns page
        2. Deletes all existing columns (dismissing the confirmation dialog)
        3. Navigates to Preprocessing page
        4. Updates column descriptions (dismissing the confirmation dialog)
        5. Returns to Columns page to verify the update
        
        Args:
            page: Playwright page fixture (authenticated)
            config: Configuration fixture from conftest.py
        """
        base_url = config.get("base_url", "http://localhost:8040")
        
        # Initialize page objects
        columns_page = ColumnsPage(page)
        preprocessing_page = PreprocessingPage(page)
        
        # Step 1: Navigate to home page
        page.goto(base_url)
        
        # Step 2: Navigate to Columns page and delete all columns
        print("[Test] Navigating to Columns page...")
        columns_page.navigate()
        
        print("[Test] Deleting all columns (dismissing confirmation)...")
        columns_page.delete_all_columns(confirm=True)
        
        # Verification 1: Check that the columns list is empty after deletion
        print("[Test] Verifying columns list is empty after deletion...")
        columns_page.verify_columns_list_empty()
        
        # Step 3: Navigate to Preprocessing page
        print("[Test] Navigating to Preprocessing page...")
        preprocessing_page.navigate()
        
        # Step 4: Update columns description
        print("[Test] Updating columns description (dismissing confirmation)...")
        preprocessing_page.update_columns_description(confirm=True)
        
        # Step 5: Return to Columns page to verify
        print("[Test] Returning to Columns page to verify...")
        columns_page.navigate()
        
        # Verify the page loaded successfully
        columns_page.verify_page_loaded()
        
        # Verification 2: Check that the columns list is populated after update
        print("[Test] Verifying columns list is populated after update...")
        columns_page.verify_columns_list_populated()
        
        print("[Test] ✓ Columns management workflow completed successfully")


# This can be run as a standalone test or as part of the full suite
if __name__ == "__main__":
    pytest.main([__file__, "-v"])
