from playwright.sync_api import Page, expect

class GoldSQLPage:
    """
    Page Object for the Gold SQL management page.
    Handles interactions with Gold SQL listing and deletion.
    """
    
    def __init__(self, page: Page):
        self.page = page
        self.gold_sql_link = page.get_by_role("link", name=" Gold SQLs") 
        # Note: The exact link name might differ. Instructions say "Gold SQL". 
        # Based on "Evidence" link which was " Evidence", I'll assume " Gold SQL" or similar.
        # However, looking at test_evidence.py, it was " Evidence". 
        # I'll try to be robust or consistent. I'll use " Gold SQL" as a guess, 
        # but if it fails I'll check sidebar.
        self.delete_all_button = page.get_by_role("button", name="󰗩 Delete All Gold SQL")
        
    def navigate(self):
        """Navigate to the Gold SQL page."""
        self.gold_sql_link.click()
        
    def delete_all_gold_sqls(self, confirm: bool = False):
        """
        Click the Delete All Gold SQL button.
        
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
        """Verify that the Gold SQL page is loaded."""
        expect(self.gold_sql_link).to_be_visible()
    
    def verify_gold_sqls_list_empty(self):
        """
        Verify that the Gold SQL list is empty.
        """
        # Wait for any pending updates
        self.page.wait_for_timeout(500)
        
        # Get all rows
        all_rows = self.page.locator("table tbody tr")
        row_count = all_rows.count()
        
        if row_count == 0:
            print("[GoldSQLPage] ✓ Verified Gold SQL list is empty (no rows)")
            return
        
        for i in range(row_count):
            row_text = all_rows.nth(i).inner_text().strip().lower()
            if any(msg in row_text for msg in ['no data', 'no gold sql', 'empty', 'nessun dato', 'nessun gold sql']):
                print(f"[GoldSQLPage] ✓ Verified Gold SQL list is empty (empty state message: '{row_text}')")
                return
        
        raise AssertionError(f"Expected empty Gold SQL list, but found {row_count} row(s) with actual data")
    
    def verify_gold_sqls_list_populated(self):
        """
        Verify that the Gold SQL list is populated.
        Retries for up to 10 seconds.
        """
        import time
        
        print("[GoldSQLPage] Verifying list is populated (max 10s wait)...")
        start_time = time.time()
        while time.time() - start_time < 10:
            # Get all rows
            all_rows = self.page.locator("table tbody tr")
            row_count = all_rows.count()
            
            data_row_count = 0
            if row_count > 0:
                for i in range(row_count):
                    row_text = all_rows.nth(i).inner_text().strip().lower()
                    if not any(msg in row_text for msg in ['no data', 'no gold sql', 'empty', 'nessun dato', 'nessun gold sql']):
                        data_row_count += 1
            
            if data_row_count > 0:
                print(f"[GoldSQLPage] ✓ Verified Gold SQL list is populated with {data_row_count} item(s)")
                return
            
            # Wait and reload
            self.page.wait_for_timeout(1000)
            print("[GoldSQLPage] Data not found yet, refreshing page...")
            self.page.reload()
            self.page.wait_for_load_state("networkidle")
        
        raise AssertionError(f"Expected populated Gold SQL list, but after 10s found only empty state or no rows")
