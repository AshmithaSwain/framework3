class LoginPage:
    un = "id","user-name"
    pwd = "id","password"
    Loginbtn = "id","login-button"

    def __init__(self,driver):
        self.driver = driver

    def username(self,user):
        self.driver.find_element(*LoginPage.un).send_keys(user)

    def password(self,password):
        self.driver.find_element(*LoginPage.pwd).send_keys(password)

    def loginbtn(self):
        self.driver.find_element(*LoginPage.Loginbtn).click()
