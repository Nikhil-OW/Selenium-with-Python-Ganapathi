import pytest
import pytest_check as check

from Config.config import TestData
from pages.AddEmployeePage import AddEmployeesPage
from pages.DeleteEmployeePage import DeleteEmployeePage
from pages.ExcelReader import ExcelReader
from pages.LeaveManagementPage import LeaveManagementPage
from pages.PageUtilities import PageUtilities
from tests.test_base import BaseTest



@pytest.mark.run(order=4)
class Test04_DeleteEmployee(BaseTest):

    excel_reader = ExcelReader()

    excel_reader.generate_and_write_excel(r"C:\Users\admin\PycharmProjects\PyTestDemoFramework\TestData.xlsx",
                                          "addEmployee")
    test_data = excel_reader.read_excel_data(r"C:\Users\admin\PycharmProjects\PyTestDemoFramework\TestData.xlsx",
                                             "addEmployee")

    test_data_login_csv=excel_reader.read_csv_file_data_login(r"C:\Users\admin\PycharmProjects\PyTestDemoFramework\test_data.csv")

    @pytest.mark.parametrize("data_row", test_data_login_csv)
    def test_01_login(self, driver, logger,data_row):
        logger.info("Login test started")
        page_util = PageUtilities(driver)
        page_util.do_login(data_row['username'], data_row['password'])
        logger.info("Login test completed")
        self.AddEmployee = AddEmployeesPage(driver)
        self.AddEmployee.clicking_employee()
        self.AddEmployee.clicking_add_employee()
        flag = self.AddEmployee.get_add_employee_header_name()
        assert flag



    @pytest.mark.parametrize("firstname,lastname,empid,email,role,password,dob,joiningdate,qualifications,department,gender,mobilenumber,bloodgroup,designation,salary,location,reportingto",test_data)
    def test_02_filling_new_employee_infodata(self,driver,logger,firstname,lastname,empid,email,role,password,dob,joiningdate,qualifications,department,gender,mobilenumber,bloodgroup,designation,salary,location,reportingto):
        logger.info("Adding the new employee info one by one")
        self.AddEmployee = AddEmployeesPage(driver)
        self.AddEmployee.filling_new_employee_information(firstname, lastname, empid, email, role, password, dob,
                                                          joiningdate, qualifications, department, gender, mobilenumber,
                                                          bloodgroup, designation, salary, location, reportingto)
        flag = self.AddEmployee.get_saved_successfully_name()
        check.is_true(flag, "New User should be Saved Successfully")
        page_util = PageUtilities(driver)
        page_util.clicking_logout()
        current_url = page_util.get_current_url()
        check.is_in("https://dev.urbuddi.com/login", current_url, "URL contain expected text")




    test_data_newEmp = excel_reader.read_specific_columns(
         r"C:\Users\admin\PycharmProjects\PyTestDemoFramework\TestData.xlsx",
         "addEmployee",["email", "password"])



    @pytest.mark.parametrize("email,password",test_data_newEmp)
    def test_03_clicking_leave_management_apply_leave(self,driver,logger,email,password):
        logger.info("Login with newly created employee credencials")
        page_util = PageUtilities(driver)
        page_util.do_login(email, password)
        self.leave_management_page=LeaveManagementPage(driver)
        logger.info("Went to the leave_management page for applying leave")
        self.leave_management_page.clicking_leave_management()
        self.leave_management_page.clicking_apply_leave()
        self.leave_management_page.getting_lop_warning()
        flag = self.leave_management_page.get_leave_apply_header_name()
        assert flag



    test_data_leave = excel_reader.read_excel_data(
        r"C:\Users\admin\PycharmProjects\PyTestDemoFramework\TestData.xlsx",
        "leavedata")

    @pytest.mark.parametrize("fromdate,todate,subject,reason,requesttype", test_data_leave)
    def test_04_applying_leave(self, driver, logger,fromdate, todate, subject, reason, requesttype):
        self.leave_management_page = LeaveManagementPage(driver)
        self.leave_management_page.going_to_leave_management_apply_leave(fromdate, todate, subject, reason, requesttype)
        flag = self.leave_management_page.get_leave_applied_successfully_name()
        check.is_true(flag, "Leave Applied Successfully")
        page_util = PageUtilities(driver)
        page_util.clicking_logout()
        current_url = page_util.get_current_url()
        check.is_in("https://dev.urbuddi.com/login", current_url, "URL contain expected text")



    test_data_empID = excel_reader.read_specific_columns(
        r"C:\Users\admin\PycharmProjects\PyTestDemoFramework\TestData.xlsx",
        "addEmployee", ["empid", "email"])


    @pytest.mark.parametrize("empid,email",test_data_empID)
    def test_05_approve_or_reject_leave(self,driver,logger,empid,email):
        logger.info("Login with Admin credentials for approving or rejecting leave")
        page_util = PageUtilities(driver)
        page_util.do_login(TestData.USERNAME, TestData.PASSWORD)
        self.leave_management_page = LeaveManagementPage(driver)
        self.leave_management_page.approve_leave_management_apply_leave(empid)
        flag = self.leave_management_page.get_leave_approved_name()
        check.is_true(flag, "Leave Approved Successfully")
        page_util = PageUtilities(driver)
        page_util.clicking_logout()
        current_url = page_util.get_current_url()
        check.is_in("https://dev.urbuddi.com/login", current_url, "URL contain expected text")





    test_data_delete_emp = excel_reader.read_specific_columns(
        r"C:\Users\admin\PycharmProjects\PyTestDemoFramework\TestData.xlsx",
        "addEmployee", ["email","password"])


    @pytest.mark.parametrize("email,password",test_data_delete_emp)
    def test_06_delete_employee(self,driver,logger,email,password):
        logger.info("Login with Admin credentials for approving or rejecting leave")
        page_util = PageUtilities(driver)
        page_util.do_login(TestData.USERNAME, TestData.PASSWORD)
        self.delete_employee=DeleteEmployeePage(driver)
        self.delete_employee.deleting_employee(email)
        flag=self.delete_employee.get_delete_success_name()
        check.is_true(flag, "Employee Deleted Successfully")
        page_util = PageUtilities(driver)
        page_util.clicking_logout()
        current_url = page_util.get_current_url()
        check.is_in("https://dev.urbuddi.com/login", current_url, "URL contain expected text")