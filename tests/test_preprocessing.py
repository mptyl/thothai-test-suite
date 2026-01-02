"""
Test suite for Preprocessing functionality.
"""

import pytest
import sys
import os
from playwright.sync_api import Page

# Add project root to path to allow imports
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from pages.preprocessing_page import PreprocessingPage

class TestPreprocessing:
    """Test cases for Preprocessing workflow."""
    
    def test_run_preprocessing(self, page: Page):
        """
        Test the Run Preprocessing functionality.
        
        This test:
        1. Selects the 'Demo' workspace
        2. Accesses Preprocessing page
        3. Clicks 'Run Preprocessing'
        4. Verifies success message
        
        Args:
            page: Playwright page fixture (authenticated session)
        """
        preprocessing_page = PreprocessingPage(page)
        
        # Step a: Select Demo workspace
        print("[Test] Navigating to Preprocessing page to select workspace...")
        preprocessing_page.navigate()
        print("[Test] Selecting 'Demo' workspace...")
        preprocessing_page.select_workspace("Demo")
        
        # Step b: Run Preprocessing
        print("[Test] Running Preprocessing...")
        preprocessing_page.run_preprocessing(timeout=60000)
        
        print("[Test] ✓ Preprocessing workflow completed successfully")

if __name__ == "__main__":
    pytest.main([__file__, "-v"])
