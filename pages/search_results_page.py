from selenium.common.exceptions import TimeoutException
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC

from pages.base_page import BasePage


class WikipediaSearchResultsPage(BasePage):
    RESULTS_CONTAINER = (By.CLASS_NAME, "mw-search-results")
    RESULT_LINKS = (
        By.CSS_SELECTOR,
        ".mw-search-results .mw-search-result-heading a",
    )
    CONTENT_ROOT = (By.ID, "mw-content-text")
    NO_RESULTS_TEXTS = ("Соответствий запросу не найдено", "Создать страницу")

    def open_result_with_title(self, title: str) -> None:
        locator = (
            By.XPATH,
            f"//div[@class='mw-search-result-heading']/a[@title='{title}'] | "
            f"//ul[@class='mw-search-results']//a[@title='{title}'] | "
            f"//div[contains(@class, 'mw-search-result')]//a[@title='{title}']",
        )

        try:
            self.wait_for(self.RESULTS_CONTAINER)
            self.wait_for_all(self.RESULT_LINKS)
            link = self.wait_for(locator, EC.element_to_be_clickable)
            link.click()
        except TimeoutException:
            # Если поиск сразу открыл статью, проверяем, что URL уже содержит нужный заголовок.
            self.wait.until(EC.title_contains(title))

    def has_no_results_message(self) -> bool:
        self.wait_for(self.CONTENT_ROOT)
        try:
            self.wait.until(
                lambda driver: any(
                    message in driver.page_source for message in self.NO_RESULTS_TEXTS
                )
            )
            return True
        except TimeoutException:
            return False

