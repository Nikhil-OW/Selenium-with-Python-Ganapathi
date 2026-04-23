import pytest
import pytest_check as check

from Config.config import TestData
from pages.AddEmployeePage import AddEmployeesPage
from pages.ExcelReader import ExcelReader
from pages.PageUtilities import PageUtilities
from tests.test_base import BaseTest


@pytest.mark.run(order=2)
class Test02_AddEmployeePage(BaseTest):



    excel_reader = ExcelReader()
    excel_reader.generate_and_write_excel(r"C:\Users\admin\PycharmProjects\PyTestDemoFramework\TestData.xlsx",
                                          "addEmployee")
    test_data = excel_reader.read_excel_data(r"C:\Users\admin\PycharmProjects\PyTestDemoFramework\TestData.xlsx",
                                             "addEmployee")
    test_data_login_csv=excel_reader.read_csv_file_data_login(r"C:\Users\admin\PycharmProjects\PyTestDemoFramework\test_data.csv")



    @pytest.mark.parametrize("data_row",test_data_login_csv)
    def test_01_clicking_emp_to_add_employee(self,driver,logger,data_row):
        page_util = PageUtilities(driver)
        page_util.do_login(data_row['username'],data_row['password'])
        self.AddEmployee=AddEmployeesPage(driver)
        logger.info("Go to Employee for Adding new Employee")
        self.AddEmployee.clicking_employee()
        self.AddEmployee.clicking_add_employee()
        flag=self.AddEmployee.get_add_employee_header_name()
        assert flag


    @pytest.mark.parametrize("firstname,lastname,empid,email,role,password,dob,joiningdate,qualifications,department,gender,mobilenumber,bloodgroup,designation,salary,location,reportingto",test_data)
    def test_02_filling_new_employee_data(self,driver,logger,firstname,lastname,empid,email,role,password,dob,joiningdate,qualifications,department,gender,mobilenumber,bloodgroup,designation,salary,location,reportingto):
        logger.info("Adding the new employee info one by one")
        self.AddEmployee = AddEmployeesPage(driver)
        self.AddEmployee.filling_new_employee_information(firstname,lastname,empid,email,role,password,dob,joiningdate,qualifications,department,gender,mobilenumber,bloodgroup,designation,salary,location,reportingto)
        flag=self.AddEmployee.get_saved_successfully_name()
        check.is_true(flag, "New User should be Saved Successfully")
        page_util=PageUtilities(driver)
        page_util.clicking_logout()
        current_url=page_util.get_current_url()
        check.is_in("https://dev.urbuddi.com/login", current_url, "URL contain expected text")