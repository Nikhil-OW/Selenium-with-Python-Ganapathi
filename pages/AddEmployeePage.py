
from selenium.common import NoSuchElementException
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import Select

from pages.BasePage import BasePage
from pages.PageUtilities import PageUtilities


class AddEmployeesPage(BasePage):

    def __init__(self,driver):
        super().__init__(driver)

    Employ=(By.XPATH,"//p[text()='Employees']")
    AddEmp = (By.XPATH,"//button[text()='Add Employee']")
    ADDEMPLOYEENAME=(By.XPATH,"//p[text()='Add Employee']")


    FIRSTNAME = (By.XPATH,"//input[@name='firstName']")
    LASTNAME = (By.XPATH,"//input[@name='lastName']")
    EMPID = (By.ID,"employeeID")
    EMAIL = (By.XPATH,"//input[@name='email']")
    ROLE = (By.ID,"role")
    ROLELIST=(By.XPATH,"//select[@id='role']/option")
    PASSWORD = (By.XPATH,"//input[@name='password']")
    DOB = (By.XPATH,"//input[@name='dob']")
    JOININGDATE = (By.XPATH,"//input[@name='joiningDate']")
    QUALIFICATION = (By.XPATH,"//select[@id='qualifications']")
    DEPARTMENT = (By.XPATH,"//input[@name='department']")
    GENDER = (By.XPATH,"//select[@id='gender']")
    MOBILENUMBER = (By.XPATH,"//input[@name='mobileNumber']")
    BLOODGROUP = (By.XPATH,"//select[@id='bloodGroup']")
    DESIGNATION = (By.XPATH,"//input[@name='designation']")
    SALARY = (By.XPATH,"//input[@id='salary']")
    LOCATION = (By.XPATH,"//input[@name='location']")
    REPORTINGTO = (By.XPATH,"//select[@id='reportingTo']")
    CERTIFICATES = (By.XPATH,"//button[normalize-space()='Certificates']")
    CERTIFICATECHECKBOX = (By.XPATH,"//button[normalize-space()='Certificates']//following-sibling::div//input")
    ADD=(By.XPATH,"//button[text()='Add']")
    SUCCESS=(By.XPATH,"(//div[@role='status' and text()='Saved Successfully'])[2]")
    LOGOUT = (By.XPATH, "//p[text()='Logout']")
    YES = (By.XPATH, "//button[text()='Yes']")


    def clicking_employee(self):
        try:
            self.do_click(self.Employ)
        except NoSuchElementException:
            print("No element found")

    def clicking_add_employee(self):
        try:
            self.do_click_without_scroll(self.AddEmp)
        except NoSuchElementException:
            print("No element found")

    def get_add_employee_header_name(self):
        return self.is_displayed_element(self.ADDEMPLOYEENAME)


    def entering_first_name(self,firstname):
        self.do_send_keys(self.FIRSTNAME,firstname)

    def entering_last_name(self,lastname):
        self.do_send_keys(self.LASTNAME,lastname)

    def entering_empid(self,empid):
        self.do_send_keys(self.EMPID,empid)

    def entering_email(self,email):
        self.do_send_keys(self.EMAIL,email)

    def entering_role(self,role):
        ele = self.get_element(self.ROLE)
        drop=Select(ele)
        drop.select_by_value(role)

    def entering_password(self,password):
        self.do_send_keys(self.PASSWORD,password)

    def entering_dob(self,dob):
        self.do_send_keys(self.DOB,dob)

    def entering_joining_date(self,joiningdate):
        self.do_send_keys(self.JOININGDATE,joiningdate)

    def entering_qualification(self,qualification):
        ele = self.get_element(self.QUALIFICATION)
        drop = Select(ele)
        drop.select_by_value(qualification)

    def entering_department(self,department):
        self.do_send_keys(self.DEPARTMENT,department)


    def entering_gender(self,gender):
        ele = self.get_element(self.GENDER)
        drop = Select(ele)
        drop.select_by_value(gender)

    def entering_mobile_number(self,mobilenumber):
        self.do_send_keys(self.MOBILENUMBER,mobilenumber)


    def entering_bloodgroup(self,bloodgroup):
        ele = self.get_element(self.BLOODGROUP)
        drop = Select(ele)
        drop.select_by_value(bloodgroup)

    def entering_designation(self,designation):
        self.do_send_keys(self.DESIGNATION,designation)


    def entering_salary(self,salary):
        self.do_send_keys(self.SALARY,salary)

    def entering_location(self,location):
        self.do_send_keys(self.LOCATION,location)

    def entering_reporting_to(self,reportingto):
        ele=self.get_element(self.REPORTINGTO)
        drop = Select(ele)
        drop.select_by_value(reportingto)

    def clicking_certificates(self):
        self.do_click(self.CERTIFICATES)
        checkboxes=self.get_elements(self.CERTIFICATECHECKBOX)

        for checkbox in checkboxes:
            self.driver.execute_script(
                "arguments[0].scrollIntoView({block: 'center'});", checkbox
            )
            if not checkbox.is_selected():
                checkbox.click()


    def clicking_add_button(self):
        self.do_click(self.ADD)

    def get_saved_successfully_name(self):
        return self.is_displayed_element(self.SUCCESS)



    def filling_new_employee_information(self,firstname,lastname,empid,email,role,password,dob,joiningdate,qualification,department,gender,
                                         mobilenumber,bloodgroup,designation,salary,location,reportingto):
        try:
            self.entering_first_name(firstname)
            self.entering_last_name(lastname)
            self.entering_empid(empid)
            self.entering_email(email)
            self.entering_role(role)
            self.entering_password(password)
            self.entering_dob(dob)
            self.entering_joining_date(joiningdate)
            self.entering_qualification(qualification)
            self.entering_department(department)
            self.entering_gender(gender)
            self.entering_mobile_number(mobilenumber)
            self.entering_bloodgroup(bloodgroup)
            self.entering_designation(designation)
            self.entering_salary(salary)
            self.entering_location(location)
            self.entering_reporting_to(reportingto)
            self.clicking_certificates()
            self.clicking_add_button()
        except NoSuchElementException:
            print("No element found")