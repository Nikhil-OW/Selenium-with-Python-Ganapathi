import time

from selenium.webdriver.common.by import By

from pages.BasePage import BasePage


class LeaveManagementPage(BasePage):

    def __init__(self,driver):
        super().__init__(driver)

    # Locators
    LEAVEMANAGEMENT=(By.XPATH,"//a[@href='/leave_management']//p[text()='Leave Management']")
    APPLYLEAVE=(By.XPATH,"//button[text()='Apply Leave']")

    LOPWARNING=(By.XPATH,"//p[text()='LOP Warning']")
    OK=(By.XPATH,"//button[text()='Ok']")

    LEAVEAPPLYNAME=(By.XPATH,"//p[text()='Apply Leave']")

    FROM=(By.XPATH,"//input[@id='fromDate']")
    FROMDATE=(By.XPATH,"//input[@placeholder='From']")
    FROMDATEDATA=(By.XPATH,"//span[text()='8']")
    TODATE=(By.XPATH,"//input[@placeholder='To']")


    TO=(By.XPATH,"//input[@id='toDate']")
    SUBJECT=(By.XPATH,"//input[@name='subject']")
    REASON=(By.XPATH,"//textarea[@name='reason']")
    LEAVE=(By.XPATH,"//input[@id='leave']")
    WORKFROMHOME=(By.XPATH,"//input[@id='workFromHome']")
    SUBMIT=(By.XPATH,"//button[text()='Submit']")
    LEAVESUCCESS=(By.XPATH,"//div[text()='Leave Applied Successfully']")


    LOGOUT=(By.XPATH,"//p[text()='Logout']")
    YES=(By.XPATH,"//button[text()='Yes']")

    REQUESTS=(By.XPATH,"//button[text()='Requests']")
    SEARCHBYEMPID=(By.XPATH,"(//div[@ref='eWrapper' and @role='presentation'])[5]")
    SLIDER=(By.XPATH,"//div[@class='ag-body-horizontal-scroll']//div[@ref='eViewport']")
    SLIDERTOP=(By.XPATH,"//div[@class='ag-body-vertical-scroll-viewport' and@ref='eViewport']")
    APPROVE=(By.XPATH,"//button[text()='Approve']")
    REJECT=(By.XPATH,"//button[text()='Reject']")
    LEAVEAPPROVED=(By.XPATH,"//div[text()='Leave Approved']")

    LOGOUT = (By.XPATH, "//p[text()='Logout']")
    YES = (By.XPATH, "//button[text()='Yes']")

    # Actions
    def clicking_leave_management(self):
        self.do_click(self.LEAVEMANAGEMENT)
        self.driver.execute_script("window.scrollTo(0, 0);")


    def clicking_apply_leave(self):
        self.do_click_without_scroll(self.APPLYLEAVE)



    def getting_lop_warning(self):
        time.sleep(1)
        flag=self.is_displayed_element(self.OK)
        if flag:
            self.do_click(self.OK)


    def get_leave_apply_header_name(self):
        return self.is_displayed_element(self.LEAVEAPPLYNAME)



    def entering_from_date(self,from_date):
        self.do_send_keys(self.FROM,from_date)

    def entering_from_date_update(self,fromdate):
        self.select_date(self.FROMDATE,fromdate)




    def entering_to_date_update(self,todate):
        self.select_date(self.TODATE,todate)

    def entering_subject(self,subject):
        self.do_send_keys(self.SUBJECT,subject)

    def entering_reason(self,reason):
        self.do_send_keys(self.REASON,reason)

    def selecting_request_type(self,request_type):
        if request_type=="leave":
            self.do_click(self.LEAVE)
        if request_type=="workfromhome":
            self.do_click(self.WORKFROMHOME)

    def clicking_submit(self):
        self.do_click(self.SUBMIT)

    def get_leave_applied_successfully_name(self):
        return self.is_displayed_element(self.LEAVESUCCESS)


    def clicking_logout_button(self):
        self.do_click(self.LOGOUT)
        self.do_click(self.YES)

    def get_current_url(self):
        return self.driver.current_url


    def clicking_requests(self):
        self.do_click(self.REQUESTS)


    def move_to_right(self):
        self.do_slider(self.SLIDER)

    def move_to_top_and_bottom(self):
        self.do_slider_to_bottom(self.SLIDERTOP)


    def search_by_empID(self,empID):
        self.do_sendkeys_actions(self.SEARCHBYEMPID,empID)



    def approve_leave(self):
        self.do_click(self.APPROVE)


    def reject_leave(self):
        self.do_click(self.REJECT)

    def get_leave_approved_name(self):
        return self.is_displayed_element(self.LEAVEAPPROVED)


    def going_to_leave_management_apply_leave(self,fromdate,todate,subject,reason,requesttype):
        self.entering_from_date_update(fromdate)
        self.entering_to_date_update(todate)
        self.entering_subject(subject)
        self.entering_reason(reason)
        self.selecting_request_type(requesttype)
        self.clicking_submit()



    def approve_leave_management_apply_leave(self,empID):
        self.clicking_leave_management()
        self.clicking_requests()
        self.move_to_right()
        self.search_by_empID(empID)
        self.approve_leave()