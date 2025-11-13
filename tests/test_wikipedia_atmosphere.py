import re

import pytest

from pages.article_page import WikipediaArticlePage
from pages.main_page import WikipediaMainPage
from pages.search_results_page import WikipediaSearchResultsPage


def test_wikipedia_oxygen_content_is_expected(driver):
    result = "Не пройдено"

    try:
        main_page = WikipediaMainPage(driver)
        main_page.open_main()
        main_page.search("Земля")

        search_results_page = WikipediaSearchResultsPage(driver)
        search_results_page.open_result_with_title("Земля")

        article_page = WikipediaArticlePage(driver)
        article_page.wait_until_loaded()
        article_page.scroll_to_atmosphere_section()
        paragraph_text = article_page.get_atmosphere_paragraph_text()

        normalized = paragraph_text.replace("\u00a0", " ")
        oxygen_pattern = re.compile(r"20[,.]95\s*%")
        if oxygen_pattern.search(normalized):
            result = "Пройдено"
        else:
            pytest.fail(
                "Ожидаемое содержание кислорода (20,95%) не найдено в первом "
                f"параграфе раздела. Текст параграфа: {paragraph_text[:300]}..."
            )
    except Exception:
        result = "Не пройдено"
        raise
    finally:
        print("\n" + "=" * 50)
        print(f"РЕЗУЛЬТАТ ТЕСТА: {result}")
        print("=" * 50)

