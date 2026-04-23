import allure
import pytest
import logging
import os
import re


from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.firefox.options import Options as FirefoxOptions

from Config.config import TestData





@pytest.fixture(params=["chrome"],scope="class")
def driver(request):

    if request.param == "chrome":
        chrome_options = Options()
        chrome_options.add_argument("--disable-notifications")
        prefs = {
            "profile.default_content_setting_values.notifications": 2
        }
        chrome_options.add_experimental_option("prefs", prefs)
        driver = webdriver.Chrome(options=chrome_options)


    elif request.param == "firefox":
        firefox_options = FirefoxOptions()
        # Disable notifications in Firefox
        firefox_options.set_preference("dom.webnotifications.enabled", False)
        firefox_options.set_preference("dom.push.enabled", False)
        driver = webdriver.Firefox(options=firefox_options)

    driver.maximize_window()
    driver.get(TestData.BASE_URL)
    yield driver
    driver.close()



@pytest.hookimpl(hookwrapper=True, tryfirst=True)
def pytest_runtest_makereport(item, call):
    # Execute all other hooks
    outcome = yield
    rep = outcome.get_result()

    # Only handle the call phase (test execution, not setup/teardown)
    if rep.when == "call" and rep.failed:
        driver = item.funcargs.get("driver")  # Get driver from test's fixture
        if driver:
            try:
                screenshot = driver.get_screenshot_as_png()
                allure.attach(
                    screenshot,
                    name="screenshot_on_failure",
                    attachment_type=allure.attachment_type.PNG
                )
            except Exception as e:
                print(f"Could not take screenshot: {e}")


@pytest.fixture
def logger(request):
    """
    Returns a logger object for the current test function.
    - Logs to console and a separate file per test.
    - Automatically sanitizes test function names for safe filenames.
    """
    # 1. Create logs directory if not exists
    logs_dir = "logs"
    os.makedirs(logs_dir, exist_ok=True)

    # 2. Get the test function name
    test_name = request.node.name

    # 3. Sanitize test name for filename
    # Replace characters illegal in Windows/Linux file paths with "_"
    safe_name = re.sub(r'[\\/*?:"<>|[\]+]', "_", test_name)

    # 4. Truncate long filenames to avoid OS limits
    if len(safe_name) > 150:
        safe_name = safe_name[:150]

    # 5. Create logger
    log = logging.getLogger(test_name)
    log.setLevel(logging.INFO)

    if not log.handlers:
        # File handler: logs go to logs/<safe_name>.log
        file_path = os.path.join(logs_dir, f"{safe_name}.log")
        file_handler = logging.FileHandler(file_path, mode="w", encoding="utf-8")
        file_formatter = logging.Formatter(
            '%(asctime)s - %(name)s - %(levelname)s - %(message)s'
        )
        file_handler.setFormatter(file_formatter)
        log.addHandler(file_handler)

        # Stream handler: logs also go to console
        stream_handler = logging.StreamHandler()
        stream_formatter = logging.Formatter(
            '%(name)s - %(levelname)s - %(message)s'
        )
        stream_handler.setFormatter(stream_formatter)
        log.addHandler(stream_handler)

    yield log

    # 6. Cleanup handlers after test
    for handler in log.handlers:
        handler.close()
        log.removeHandler(handler)
