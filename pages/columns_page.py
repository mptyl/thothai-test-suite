from playwright.sync_api import Page, expect


class ColumnsPage:
    """
    Page Object for the Columns management page.
    Handles interactions with column listing, deletion, and updates.
    """
    
    def __init__(self, page: Page):
        self.page = page
        self.columns_link = page.get_by_role("link", name=" Columns")
        self.delete_all_button = page.get_by_role("button", name="󰗩 Delete All Columns")
        
    def navigate(self):
        """Navigate to the Columns page."""
        self.columns_link.click()
        
    def delete_all_columns(self, confirm: bool = False):
        """
        Click the Delete All Columns button.
        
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
        """Verify that the Columns page is loaded."""
        expect(self.columns_link).to_be_visible()
    
    def verify_columns_list_empty(self):
        """
        Verify that the columns list is empty.
        This checks that there are no column items displayed on the page.
        Excludes rows that contain "No data" or similar empty state messages.
        """
        # Wait for any pending updates
        self.page.wait_for_timeout(500)
        
        # Get all rows
        all_rows = self.page.locator("table tbody tr")
        row_count = all_rows.count()
        
        # Check if the table is empty or only contains empty state messages
        if row_count == 0:
            print("[ColumnsPage] ✓ Verified columns list is empty (no rows)")
            return
        
        # If there are rows, check if they're all empty state messages
        for i in range(row_count):
            row_text = all_rows.nth(i).inner_text().strip().lower()
            # Check for common empty state messages
            if any(msg in row_text for msg in ['no data', 'no columns', 'empty', 'nessun dato', 'nessuna colonna']):
                print(f"[ColumnsPage] ✓ Verified columns list is empty (empty state message: '{row_text}')")
                return
        
        # If we get here, there are actual data rows
        raise AssertionError(f"Expected empty columns list, but found {row_count} row(s) with actual data")
    
    def verify_columns_list_populated(self):
        """
        Verify that the columns list is populated with at least one column.
        This checks that there is at least one column item displayed on the page.
        Excludes rows that contain "No data" or similar empty state messages.
        """
        # Wait for any pending updates
        self.page.wait_for_timeout(500)
        
        # Get all rows
        all_rows = self.page.locator("table tbody tr")
        row_count = all_rows.count()
        
        # Check if there are any rows
        if row_count == 0:
            raise AssertionError("Expected populated columns list, but found no rows")
        
        # Check if all rows are empty state messages
        data_row_count = 0
        for i in range(row_count):
            row_text = all_rows.nth(i).inner_text().strip().lower()
            # Skip rows with empty state messages
            if not any(msg in row_text for msg in ['no data', 'no columns', 'empty', 'nessun dato', 'nessuna colonna']):
                data_row_count += 1
        
        if data_row_count == 0:
            raise AssertionError(f"Expected populated columns list, but all {row_count} row(s) are empty state messages")
        
        print(f"[ColumnsPage] ✓ Verified columns list is populated with {data_row_count} column(s)")
