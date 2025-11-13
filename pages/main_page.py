from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys

from pages.base_page import BasePage


class WikipediaMainPage(BasePage):
    SEARCH_INPUT = (By.NAME, "search")

    def open_main(self) -> None:
        self.open("https://ru.wikipedia.org")

    def search(self, query: str) -> None:
        self.fill(self.SEARCH_INPUT, query)
        search_field = self.wait_for(self.SEARCH_INPUT)
        search_field.send_keys(Keys.ENTER)

