from pages.home import Home

class Login:
    def __init__(self,page):
        self.page = page
        self.username_input = page.get_by_test_id("data-testid Username input field")
        self.password_input = page.get_by_test_id("data-testid Password input field")
        self.login_button = page.get_by_test_id("data-testid Login button")
        self.login_error = page.get_by_test_id("data-testid Alert error")

    def login_into_grafana(self,url,username,password):
        self.page.goto(url)
        self.username_input.fill(username)
        self.password_input.fill(password)
        self.login_button.click()
        return Home(self.page)


