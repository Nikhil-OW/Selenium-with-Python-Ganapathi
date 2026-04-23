from selenium.common import NoSuchElementException
from selenium.webdriver.common.by import By

from pages.BasePage import BasePage


class PageUtilities(BasePage):
    def __init__(self,driver):
        self.driver=driver

    USERNAME = (By.ID, "userEmail")
    PASSWORD = (By.ID, "userPassword")
    LOGIN_BTN = (By.XPATH, "//button[text()='Login']")

    LOGOUT = (By.XPATH, "//p[text()='Logout']")
    YES = (By.XPATH, "//button[text()='Yes']")



    def do_login(self,username,password):
        try:
            self.do_send_keys(self.USERNAME,username)
            self.do_send_keys(self.PASSWORD,password)
            self.do_click(self.LOGIN_BTN)
        except NoSuchElementException:
            print("Login failed")

    def clicking_logout(self):
        self.do_click(self.LOGOUT)
        self.do_click(self.YES)


    def get_current_url(self):
        return self.driver.current_url