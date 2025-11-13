from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


class BasePage:
    def __init__(self, driver, timeout=20):
        self.driver = driver
        self.wait = WebDriverWait(driver, timeout)

    def open(self, url: str) -> None:
        self.driver.get(url)

    def wait_for(self, locator, condition=EC.presence_of_element_located):
        return self.wait.until(condition(locator))

    def wait_for_all(self, locator, condition=EC.presence_of_all_elements_located):
        return self.wait.until(condition(locator))

    def click(self, locator) -> None:
        element = self.wait_for(locator, EC.element_to_be_clickable)
        element.click()

    def fill(self, locator, value: str, clear: bool = True) -> None:
        element = self.wait_for(locator)
        if clear:
            element.clear()
        element.send_keys(value)

    def scroll_into_view(self, element) -> None:
        self.driver.execute_script(
            "arguments[0].scrollIntoView({behavior: 'smooth', block: 'center'});",
            element,
        )

