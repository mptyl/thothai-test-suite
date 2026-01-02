"""
Test suite for Evidence management functionality.
This is the first test in the general test suite.
"""

import pytest
import sys
import os
from playwright.sync_api import Page

# Add project root to path to allow imports
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from pages.evidence_page import EvidencePage
from pages.preprocessing_page import PreprocessingPage

class TestEvidenceManagement:
    """Test cases for Evidence management workflow."""
    
    def test_evidence_workflow(self, page: Page, config):
        """
        Test the complete workflow of managing evidences.
        
        This test:
        1. Selects the 'Demo' workspace
        2. Accesses Evidence page
        3. Deletes all evidence
        4. Verifies empty list
        5. Goes to Preprocessing page and loads evidence
        6. Returns to Evidence page and verifies populated list
        
        Args:
            page: Playwright page fixture (authenticated session)
        """
        base_url = config.get("base_url", "http://localhost:8040")
        
        evidence_page = EvidencePage(page)
        preprocessing_page = PreprocessingPage(page)
        
        # Step a: Select Demo workspace
        print("[Test] Navigating to Preprocessing page to select workspace...")
        preprocessing_page.navigate()
        print("[Test] Selecting 'Demo' workspace...")
        preprocessing_page.select_workspace("Demo")
        
        # Step b: Access Evidence page from home/sidebar
        print("[Test] Navigating to Evidence page...")
        evidence_page.navigate()
        
        # Step c: Delete all evidence (confirm)
        print("[Test] Deleting all evidence (confirming dialog)...")
        evidence_page.delete_all_evidences(confirm=True)
        
        # Step d: Verify empty
        print("[Test] Verifying evidence list is empty...")
        evidence_page.verify_evidences_list_empty()
        
        # Step e: Go to Preprocessing page
        print("[Test] Navigating to Preprocessing page...")
        preprocessing_page.navigate()
        
        # Step f: Load evidence (confirm)
        print("[Test] Loading evidence (confirming dialog)...")
        try:
            preprocessing_page.load_evidences(confirm=True, timeout=60000)
            print("[Test] ✓ Load Evidence operation completed successfully")
        except Exception as e:
            print(f"[Test] ✗ Load Evidence operation failed: {e}")
            raise
            
        # Step g: Return to Evidence page
        print("[Test] Returning to Evidence page...")
        evidence_page.navigate()
        
        # Step h: Verify populated
        print("[Test] Verifying evidence list is populated...")
        evidence_page.verify_evidences_list_populated()
        
        print("[Test] ✓ Evidence management workflow completed successfully")

if __name__ == "__main__":
    pytest.main([__file__, "-v"])
