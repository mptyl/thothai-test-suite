"""
Test suite for Gold SQL management functionality.
"""

import pytest
import sys
import os
from playwright.sync_api import Page

# Add project root to path to allow imports
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from pages.gold_sql_page import GoldSQLPage
from pages.preprocessing_page import PreprocessingPage

class TestGoldSQLManagement:
    """Test cases for Gold SQL management workflow."""
    
    def test_gold_sql_workflow(self, page: Page, config):
        """
        Test the complete workflow of managing Gold SQLs.
        
        This test:
        1. Selects the 'Demo' workspace
        2. Accesses Gold SQL page
        3. Deletes all Gold SQLs
        4. Verifies empty list
        5. Goes to Preprocessing page and loads Gold SQLs
        6. Returns to Gold SQL page and verifies populated list
        
        Args:
            page: Playwright page fixture (authenticated session)
        """
        base_url = config.get("base_url", "http://localhost:8040")
        
        gold_sql_page = GoldSQLPage(page)
        preprocessing_page = PreprocessingPage(page)
        
        # Step a: Select Demo workspace
        print("[Test] Navigating to Preprocessing page to select workspace...")
        preprocessing_page.navigate()
        print("[Test] Selecting 'Demo' workspace...")
        preprocessing_page.select_workspace("Demo")
        
        # Step b: Access Gold SQL page
        print("[Test] Navigating to Gold SQL page...")
        gold_sql_page.navigate()
        
        # Step c: Delete all Gold SQLs (confirm)
        print("[Test] Deleting all Gold SQLs (confirming dialog)...")
        gold_sql_page.delete_all_gold_sqls(confirm=True)
        
        # Step d: Verify empty
        print("[Test] Verifying Gold SQL list is empty...")
        gold_sql_page.verify_gold_sqls_list_empty()
        
        # Step e: Go to Preprocessing page
        print("[Test] Navigating to Preprocessing page...")
        preprocessing_page.navigate()
        
        # Step f: Load Gold SQLs (confirm)
        print("[Test] Loading Gold SQLs (confirming dialog)...")
        try:
            preprocessing_page.load_gold_sqls(confirm=True, timeout=60000)
            print("[Test] ✓ Load Gold SQL operation completed successfully")
        except Exception as e:
            print(f"[Test] ✗ Load Gold SQL operation failed: {e}")
            raise
            
        # Step g: Return to Gold SQL page
        print("[Test] Returning to Gold SQL page...")
        gold_sql_page.navigate()
        
        # Step h: Verify populated
        print("[Test] Verifying Gold SQL list is populated...")
        gold_sql_page.verify_gold_sqls_list_populated()
        
        print("[Test] ✓ Gold SQL management workflow completed successfully")

if __name__ == "__main__":
    pytest.main([__file__, "-v"])
