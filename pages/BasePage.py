import time

from selenium.webdriver import ActionChains
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait
from selenium.common.exceptions import NoSuchElementException, ElementNotInteractableException



class BasePage:
    def __init__(self,driver):
        self.driver=driver


    def do_click(self,by_locator):
        wait = WebDriverWait(
            self.driver,
            timeout=10,
            poll_frequency=1,
            ignored_exceptions=[NoSuchElementException, ElementNotInteractableException]
        )
        element=wait.until(EC.element_to_be_clickable(by_locator))
        self.driver.execute_script("arguments[0].scrollIntoView({block: 'center'});", element)
        element.click()




    def do_click_without_scroll(self,by_locator):
        wait = WebDriverWait(
            self.driver,
            timeout=10,
            poll_frequency=1,
            ignored_exceptions=[NoSuchElementException, ElementNotInteractableException]
        )
        element = wait.until(EC.element_to_be_clickable(by_locator))
        element.click()



    def do_slider(self,by_locator):
        slider = self.get_element_with_presence(by_locator)
        time.sleep(1)
        self.driver.execute_script("window.scrollBy(0, 500);")
        actions = ActionChains(self.driver)
        # Move slider by offset (x pixels)
        actions.click_and_hold(slider).move_by_offset(150, 0).release().perform()



    def do_slider_to_bottom(self,by_locator):
        slider = self.get_element_with_presence(by_locator)
        self.driver.execute_script("window.scrollBy(0, 500);")
        actions = ActionChains(self.driver)
        # Move slider by offset (x pixels)
        element=self.get_element(by_locator)
        self.driver.execute_script("arguments[0].scrollIntoView();",element)
        actions.click_and_hold(slider).move_by_offset(0, 250).release().perform()



    def get_element(self,by_locator):
        wait = WebDriverWait(
            self.driver,
            timeout=10,
            poll_frequency=1,
            ignored_exceptions=[NoSuchElementException, ElementNotInteractableException]
        )
        element=wait.until(EC.visibility_of_element_located(by_locator))
        self.driver.execute_script("arguments[0].scrollIntoView();", element)
        return element



    def get_element_with_presence(self,by_locator):
        wait = WebDriverWait(
            self.driver,
            timeout=10,
            poll_frequency=1,
            ignored_exceptions=[NoSuchElementException, ElementNotInteractableException]
        )
        element=wait.until(EC.presence_of_element_located(by_locator))
        self.driver.execute_script("arguments[0].scrollIntoView();", element)
        return element



    def get_elements(self,by_locator):
        wait = WebDriverWait(
            self.driver,
            timeout=10,
            poll_frequency=1,
            ignored_exceptions=[NoSuchElementException, ElementNotInteractableException]
        )
        return wait.until(EC.visibility_of_all_elements_located(by_locator))



    def do_send_keys(self,by_locator,text):
        wait = WebDriverWait(
            self.driver,
            timeout=10,
            poll_frequency=1,
            ignored_exceptions=[NoSuchElementException, ElementNotInteractableException]
        )
        element=wait.until(EC.visibility_of_element_located(by_locator))
        self.driver.execute_script("arguments[0].scrollIntoView();", element)
        element.clear()
        element.send_keys(text)



    def do_sendkeys_actions(self,by_locator,text):
        actions = ActionChains(self.driver)
        element=self.get_element(by_locator)
        time.sleep(1)
        actions.move_to_element(element).click().send_keys(text).perform()



    def do_click_with_actions(self,by_locator):
        actions = ActionChains(self.driver)
        element=self.get_element(by_locator)
        actions.move_to_element(element).click().perform()



    def get_element_text(self,by_locator):
        wait = WebDriverWait(
            self.driver,
            timeout=10,
            poll_frequency=1,
            ignored_exceptions=[NoSuchElementException, ElementNotInteractableException]
        )
        element = wait.until(EC.visibility_of_element_located(by_locator))
        self.driver.execute_script("arguments[0].scrollIntoView();", element)
        element.clear()
        return element.text



    def is_enabled(self,by_locator):
        wait = WebDriverWait(
            self.driver,
            timeout=10,
            poll_frequency=1,
            ignored_exceptions=[NoSuchElementException, ElementNotInteractableException]
        )
        element = wait.until(EC.visibility_of_element_located(by_locator))
        self.driver.execute_script("arguments[0].scrollIntoView();", element)
        element.is_enabled()



    def is_displayed_element(self,by_locator):
        wait = WebDriverWait(
            self.driver,
            timeout=10,
            poll_frequency=1,
            ignored_exceptions=[NoSuchElementException, ElementNotInteractableException]
        )
        element = wait.until(EC.visibility_of_element_located(by_locator))
        return element.is_displayed()



    def select_date(self,by_locator, date_str ):
        day,monthyear = date_str.split("-")
        # Open the calendar
        self.do_click(by_locator)
        # Wait until the calendar is visible
        wait = WebDriverWait(
            self.driver,
            timeout=10,
            poll_frequency=1,
            ignored_exceptions=[NoSuchElementException, ElementNotInteractableException]
        )
        wait.until(EC.visibility_of_element_located((By.CLASS_NAME, "react-datepicker-popper")))

        # Loop until the correct month and year appear
        while True:
            displayed_month = self.driver.find_element(By.CLASS_NAME, "react-datepicker__current-month").text
            dis_month_year=displayed_month.replace(" ", "")

            if dis_month_year == monthyear :
                break
            else:
                self.driver.find_element(By.CLASS_NAME, "navigation--next").click()

        # Select the day
        day_element = self.driver.find_element(By.XPATH, f"//span[text()='{day}']")
        day_element.click()