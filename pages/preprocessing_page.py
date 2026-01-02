from playwright.sync_api import Page, expect


class PreprocessingPage:
    """
    Page Object for the Preprocessing page.
    Handles interactions with preprocessing operations.
    """
    
    def __init__(self, page: Page):
        self.page = page
        self.preprocessing_link = page.get_by_role("link", name="Preprocessing")
        self.update_columns_button = page.get_by_role("button", name="󰗂 Update Columns Description")
        self.workspace_select = page.locator("#workspace-select")
        
    def navigate(self):
        """Navigate to the Preprocessing page."""
        self.page.goto("/vdb/preprocess/")
        self.page.wait_for_load_state("networkidle")
        
    def select_workspace(self, workspace_name: str):
        """
        Select a specific workspace from the dropdown.
        
        Args:
            workspace_name: Name of the workspace to select (e.g., "Demo", "codegen")
        """
        self.workspace_select.select_option(label=workspace_name)
        # Wait for the page to reload with the new workspace
        self.page.wait_for_load_state("networkidle")
        
    def load_evidences(self, confirm: bool = True, timeout: int = 60000):
        """
        Click the Load Evidences button and handle the confirmation dialog.
        
        Args:
            confirm: If True, confirms the dialog. If False, dismisses it.
            timeout: Maximum time to wait for the operation to complete (in milliseconds)
        """
        # Setup dialog handler
        if confirm:
            self.page.once("dialog", lambda dialog: dialog.accept())
        else:
            self.page.once("dialog", lambda dialog: dialog.dismiss())
        
        # Find and click the Load Evidences button
        load_button = self.page.locator("button:has-text('Load Evidence')")
        load_button.click()
        
        if confirm:
            # Wait for HTMX request to start
            print("[PreprocessingPage] Waiting for Load Evidence operation to start...")
            
            # Wait for the progress container to appear
            progress_container = self.page.locator("#evidence-container")
            
            # Wait for the operation to complete by checking when the button reappears
            # The button text changes to show the last upload time when complete
            print("[PreprocessingPage] Waiting for Load Evidence operation to complete...")
            try:
                # Wait for the progress to complete (button reappears with timestamp)
                self.page.wait_for_selector(
                    "button:has-text('Load Evidence')",
                    state="visible",
                    timeout=timeout
                )
                print("[PreprocessingPage] ✓ Load Evidence operation completed successfully")
            except Exception as e:
                print(f"[PreprocessingPage] ⚠ Load Evidence operation timed out or failed: {e}")
                # Capture the current state for debugging
                progress_text = progress_container.text_content()
                print(f"[PreprocessingPage] Progress state: {progress_text}")
                raise
        
    def load_gold_sqls(self, confirm: bool = True, timeout: int = 60000):
        """
        Click the Load Gold SQL button and handle the confirmation dialog.
        
        Args:
            confirm: If True, confirms the dialog. If False, dismisses it.
            timeout: Maximum time to wait for the operation to complete (in milliseconds)
        """
        # Setup dialog handler
        if confirm:
            self.page.once("dialog", lambda dialog: dialog.accept())
        else:
            self.page.once("dialog", lambda dialog: dialog.dismiss())
        
        # Find and click the Load Gold SQL button
        load_button = self.page.locator("button:has-text('Load Gold SQL')")
        load_button.click()
        
        if confirm:
            # Wait for HTMX request to start
            print("[PreprocessingPage] Waiting for Load Gold SQL operation to start...")
            
            # Wait for the operation to complete by checking when the button reappears
            # The button text changes to show the last upload time when complete
            print("[PreprocessingPage] Waiting for Load Gold SQL operation to complete...")
            try:
                # Wait for the progress to complete (button reappears with timestamp)
                self.page.wait_for_selector(
                    "button:has-text('Load Gold SQL')",
                    state="visible",
                    timeout=timeout
                )
                print("[PreprocessingPage] ✓ Load Gold SQL operation completed successfully")
            except Exception as e:
                print(f"[PreprocessingPage] ⚠ Load Gold SQL operation timed out or failed: {e}")
                raise

    def update_columns_description(self, confirm: bool = False):
        """
        Click the Update Columns Description button.
        
        Args:
            confirm: If True, confirms the dialog. If False, dismisses it.
        """
        if confirm:
            self.page.once("dialog", lambda dialog: dialog.accept())
        else:
            self.page.once("dialog", lambda dialog: dialog.dismiss())
        
        self.update_columns_button.click()
        
        # Wait for the operation to complete
        # The update operation can take several seconds to process
        print("[PreprocessingPage] Waiting for update operation to complete...")
        self.page.wait_for_timeout(5000)  # Wait 5 seconds for the operation
        
    def verify_page_loaded(self):
        """Verify that the Preprocessing page is loaded."""
        expect(self.preprocessing_link).to_be_visible()

    def run_preprocessing(self, confirm: bool = True, timeout: int = 120000):
        """
        Click the Run Preprocessing button and wait for completion.
        
        Args:
            confirm: If True, confirms the dialog. If False, dismisses it.
            timeout: Maximum time to wait for the operation to complete (in milliseconds). Default 120s.
        """
        # Setup dialog handler
        if confirm:
            self.page.once("dialog", lambda dialog: dialog.accept())
        else:
            self.page.once("dialog", lambda dialog: dialog.dismiss())

        # Find and click the Run Preprocessing button
        run_button = self.page.locator("button:has-text('Run Preprocessing')")
        run_button.click()
        
        if confirm:
            print("[PreprocessingPage] Waiting for Preprocessing operation to complete...")
            try:
                # Wait for the success message to appear in the container
                # The htmx request swaps the content of #preprocessing-container
                # The message is simply text within the container or a success alert
                # Note: valid msg is "Preprocessing completed successfully"
                self.page.wait_for_selector(
                    "#preprocessing-container:has-text('Preprocessing completed')",
                    state="visible",
                    timeout=timeout
                )
                print("[PreprocessingPage] ✓ Preprocessing operation completed successfully")
            except Exception as e:
                print(f"[PreprocessingPage] ⚠ Preprocessing operation timed out or failed: {e}")
                # Capture screenshot on failure
                screenshot_path = "screenshots/preprocessing_failure.png"
                self.page.screenshot(path=screenshot_path)
                print(f"[PreprocessingPage] Screenshot saved to: {screenshot_path}")
                
                # Print page text to help debug
                print(f"[PreprocessingPage] Page text content around error (first 500 chars of container):")
                try:
                    print(self.page.locator("#preprocessing-container").text_content()[:500])
                except:
                    print("Could not get #preprocessing-container text")
                raise
