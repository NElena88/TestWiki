from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC

from pages.base_page import BasePage


class WikipediaArticlePage(BasePage):
    PAGE_HEADING = (By.XPATH, "//h1[@id='firstHeading' and contains(., 'Земля')]")
    HEADER_ATMO = (By.ID, "Химический_состав_атмосферы")
    PARAGRAPH_ATMO = (
        By.XPATH,
        "//h4[@id='Химический_состав_атмосферы']/following::p[1]",
    )

    def wait_until_loaded(self) -> None:
        self.wait.until(EC.title_contains("Земля"))
        self.wait_for((By.ID, "mw-content-text"))
        self.wait_for(self.PAGE_HEADING)

    def scroll_to_atmosphere_section(self):
        header = self.wait_for(self.HEADER_ATMO)
        self.scroll_into_view(header)
        self.wait_for(self.HEADER_ATMO, EC.visibility_of_element_located)
        return header

    def get_atmosphere_paragraph_text(self) -> str:
        paragraph = self.wait_for(self.PARAGRAPH_ATMO)
        return paragraph.text

