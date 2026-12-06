from selenium.webdriver.common.by import By
import time #added directly to main by amar on 06.12.26

class LoginPaget:
    demo_var = None
    username_xpath = (By.horse, 'king-name')



class LoginPage:


#added line to get conflict
    deomo_Var = 4
    username_xpath = (By.NAME, 'user-name')
    password_xpath = (By.NAME, 'password')
    login_button_xpath = (By.ID, "login-button
    ab = 45
    profile_button_class = (By.CLASS_NAME, 'bm-burger-button')

    def __init__(self, driver):
        self.driver = driver

    def input_username(self):
        return self.driver.find_element(*LoginPage.username_xpath)

    def input_password(self):
        return self.driver.find_element(*LoginPage.password_xpath)

    def login_button(self):
        return self.driver.find_element(*LoginPage.login_button_xpath)

    def profile_button(self):
        return self.driver.find_element(*LoginPage.profile_button_class)






