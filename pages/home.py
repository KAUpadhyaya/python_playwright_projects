from playwright.sync_api import Page, expect


class Home:
    def __init__(self,page:Page):
        self.page = page
        self.profile_button = page.get_by_role("button", name="Profile")
        self.dashboard_menu_button = page.locator("p").filter(has_text="Dashboards")

    def validate_home_page_is_displayed(self):
        expect(self.profile_button).to_be_visible()

    def navigate_to_dashboard_screen(self):
        self.dashboard_menu_button.click()

    def check_if_folder_is_displayed_in_dashboard(self, folder_name):
        self.navigate_to_dashboard_screen()
        expect(self.page.locator("xpath=//a[.='"+folder_name+"']")).to_be_visible()

    def navigate_into_folder_in_dashboard(self,folder_name):
        self.navigate_to_dashboard_screen()
        self.page.get_by_role("link", name=folder_name).click()
