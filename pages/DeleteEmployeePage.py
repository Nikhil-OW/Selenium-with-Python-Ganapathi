import time

from selenium.webdriver.common.by import By

from pages.BasePage import BasePage


class DeleteEmployeePage(BasePage):
    def __init__(self,driver):
        super().__init__(driver)


    EMPLOYEE=(By.XPATH,"//li//p[text()='Employees']")
    EMAIL=(By.XPATH,"(//div[@ref='eWrapper' and @role='presentation'])[13]")
    CHECKBOX=(By.XPATH,"//div[@ref='eCheckbox']")
    #DELETE=(By.XPATH,"//*[local-name()='svg']//*[local-name()='path' and @d='M6 19c0 1.1.9 2 2 2h8c1.1 0 2-.9 2-2V7H6v12zM8 9h8v10H8V9zm7.5-5l-1-1h-5l-1 1H5v2h14V4z']")
    DELETE=(By.XPATH,"//button[@class='deleteIcon']")

    DELETESUCCESS=(By.XPATH,"(//div[text()='Employee Deleted Successfully'])[2]")



    def clicking_employee(self):
        self.do_click(self.EMPLOYEE)


    def filter_by_email(self,email):
        self.do_sendkeys_actions(self.EMAIL,email)
        time.sleep(1)

    def clicking_checkbox(self):
        self.do_click(self.CHECKBOX)

    def clicking_delete_button(self):
        self.do_click(self.DELETE)
        time.sleep(1)


    def get_delete_success_name(self):
        return self.is_displayed_element(self.DELETESUCCESS)


    def deleting_employee(self,email):
        self.clicking_employee()
        self.filter_by_email(email)
        self.clicking_checkbox()
        self.clicking_delete_button()