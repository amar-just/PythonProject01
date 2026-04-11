import pytest
import time

from POM import LoginPage
from ReadcofigValues import ReadValues


class TestLogin:
    url = ReadValues.geturl()
    username = ReadValues.getusername()
    password = ReadValues.getpassword()

    def test_01(self, setup):
        self.driver = setup
        self.lp = LoginPage(self.driver)

        # time.sleep(15)
        self.driver.get(self.url)
        time.sleep(2)
        self.lp.input_username().send_keys(self.username)
        time.sleep(2)
        self.lp.input_password().send_keys(self.password)
        time.sleep(2)
        self.lp.login_button().click()
        time.sleep(3)
        time.sleep(1)
        time.sleep(0.1)
        time.sleep(0.1)
        time.sleep(0.1)
        print('1')
        if self.lp.profile_button().is_displayed():
            assert True
        else:
            assert False

