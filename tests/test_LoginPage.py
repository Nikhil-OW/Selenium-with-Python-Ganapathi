import pytest

from pages.ExcelReader import ExcelReader
from pages.LoginPage import LoginPage
from pages.PageUtilities import PageUtilities
from tests.test_base import BaseTest


@pytest.mark.run(order=1)
class Test01_LoginPage(BaseTest):

    excel_reader = ExcelReader()
    test_data_login_csv=excel_reader.read_csv_file_data_login(r"C:\Users\admin\PycharmProjects\PyTestDemoFramework\test_data.csv")


    @pytest.mark.parametrize("data_row",test_data_login_csv)
    def test_01_login(self,driver,data_row):
        self.login_page = LoginPage(driver)
        page_util = PageUtilities(driver)
        page_util.do_login(data_row['username'],data_row['password'])
        flag=self.login_page.get_dashboard_header_name()
        assert flag