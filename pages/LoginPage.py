from selenium.webdriver.common.by import By

from pages.BasePage import BasePage
from pages.PageUtilities import PageUtilities


class LoginPage(BasePage):

    #Locators
    Dashboard=(By.XPATH,"//div[@class='page-header-container']//p[text()='Dashboard']")


    # Constructor of the Login page class and class basepage class super constructor
    def __init__(self,driver):
        super().__init__(driver)


    # Actions Method
    def get_dashboard_header_name(self):
        return self.is_displayed_element(self.Dashboard)