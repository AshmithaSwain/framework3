# testcase1
# Open Browser
# type url
# enter right credentials
# click on login button
# close

from Pages.LoginPage import LoginPage ## or *
from time import sleep
from utilities.login_excelread import read_second_row ## or *
user, passw = read_second_row()

def testcase1(sample):
    ob = LoginPage(sample)
    ob.username(user)
    ob.password(passw)
    ob.loginbtn()
    sleep(4)
    assert sample.current_url=='https://www.saucedemo.com/inventory.html',sample.save_screenshot("screenshots/testcase1.png")#false statement

