from playwright.sync_api import Page,expect

class LoginPage:

    def __init__(self, page: Page):
        # ini isinya element2 yg ada di halaman login
        self.page = page
        self.login_btn = page.get_by_test_id("btnHeaderLogin")
        self.email = page.get_by_test_id("inputLoginEmail")
        self.password = page.get_by_test_id("inputLoginPassword")
        self.submit_btn = page.get_by_test_id("btnLoginSubmit")
        self.masuk_title = page.get_by_role("heading", name="Masuk", exact=True)
        self.error_message = page.get_by_test_id("txtLoginError")
        self.profile_btn = page.get_by_test_id("btnHeaderProfile")

    #step
    def click_login_page(self):
        self.login_btn.click()

    def input_email(self, email:str):
        self.email.fill(email)

    def input_password(self, password:str):
        self.password.fill(password)

    def click_submit(self):
        self.submit_btn.click()

    def do_login(self, email:str, password:str):
        self.input_email(email)
        self.input_password(password)
        self.click_submit()

    #expectation
    def validate_invalid_password(self):
        # expectation
        # validate error message
        expect(self.error_message).to_be_visible(timeout=30000)

    def validate_user_success_login(self):
        expect(self.profile_btn).to_be_visible()
        