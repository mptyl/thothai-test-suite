from playwright.sync_api import Page, expect


class EvidencePage:
    """
    Page Object for the Evidence management page.
    Handles interactions with evidence listing and deletion.
    """
    
    def __init__(self, page: Page):
        self.page = page
        self.evidence_link = page.get_by_role("link", name=" Evidence")
        self.delete_all_button = page.get_by_role("button", name="󰗩 Delete All Evidence")
        
    def navigate(self):
        """Navigate to the Evidence page."""
        self.evidence_link.click()
        
    def delete_all_evidences(self, confirm: bool = False):
        """
        Click the Delete All Evidence button.
        
        Args:
            confirm: If True, confirms the dialog. If False, dismisses it.
        """
        if confirm:
            self.page.once("dialog", lambda dialog: dialog.accept())
        else:
            self.page.once("dialog", lambda dialog: dialog.dismiss())
        
        self.delete_all_button.click()
        
        # Wait for the page to update after deletion
        self.page.wait_for_timeout(1000)
        
    def verify_page_loaded(self):
        """Verify that the Evidence page is loaded."""
        expect(self.evidence_link).to_be_visible()
    
    def verify_evidences_list_empty(self):
        """
        Verify that the evidence list is empty.
        This checks that there are no evidence items displayed on the page.
        """
        # Wait for any pending updates
        self.page.wait_for_timeout(500)
        
        # Get all rows
        all_rows = self.page.locator("table tbody tr")
        row_count = all_rows.count()
        
        # Check if the table is empty or only contains empty state messages
        if row_count == 0:
            print("[EvidencePage] ✓ Verified evidence list is empty (no rows)")
            return
        
        # If there are rows, check if they're all empty state messages
        for i in range(row_count):
            row_text = all_rows.nth(i).inner_text().strip().lower()
            # Check for common empty state messages
            if any(msg in row_text for msg in ['no data', 'no evidence', 'empty', 'nessun dato', 'nessuna evidence']):
                print(f"[EvidencePage] ✓ Verified evidence list is empty (empty state message: '{row_text}')")
                return
        
        # If we get here, there are actual data rows
        raise AssertionError(f"Expected empty evidence list, but found {row_count} row(s) with actual data")
    
    def verify_evidences_list_populated(self):
        """
        Verify that the evidence list is populated with at least one item.
        Retries for up to 10 seconds.
        """
        import time
        
        print("[EvidencePage] Verifying list is populated (max 10s wait)...")
        start_time = time.time()
        while time.time() - start_time < 10:
            # Get all rows
            all_rows = self.page.locator("table tbody tr")
            row_count = all_rows.count()
            
            data_row_count = 0
            if row_count > 0:
                for i in range(row_count):
                    row_text = all_rows.nth(i).inner_text().strip().lower()
                    if not any(msg in row_text for msg in ['no data', 'no evidence', 'empty', 'nessun dato', 'nessuna evidence']):
                        data_row_count += 1
            
            if data_row_count > 0:
                print(f"[EvidencePage] ✓ Verified evidence list is populated with {data_row_count} item(s)")
                return
            
            # Wait and reload
            self.page.wait_for_timeout(1000)
            print("[EvidencePage] Data not found yet, refreshing page...")
            self.page.reload()
            self.page.wait_for_load_state("networkidle")
        
        raise AssertionError(f"Expected populated evidence list, but after 10s found only empty state or no rows")
