# testcase1
# Open Browser
# type url
# enter right credentials
# click on login button
# close
import pytest

from Pages.LoginPage import LoginPage ## or *
from time import sleep
from utilities.login_excelread import * ## or *
user1, passw1 = read_second_row()

@pytest.mark.skip
def testcase1(sample):
    ob = LoginPage(sample)
    ob.username(user1)
    ob.password(passw1)
    ob.loginbtn()
    sleep(4)
    assert sample.current_url=='https://www.saucedemo.com/inventory.html',sample.save_screenshot("screenshots/testcase1.png")#false statement

# testcase2
# Open Browser
# type url
# enter wrong credentials
# click on login button
# close
user2, passw2 = read_third_row()
def testcase2(sample):
    ob2 = LoginPage(sample)
    ob2.username(user2)
    ob2.password(passw2)
    ob2.loginbtn()
    assert sample.current_url=='https://www.saucedemo.com/',sample.save_screenshot("screenshots/testcase2.png")
