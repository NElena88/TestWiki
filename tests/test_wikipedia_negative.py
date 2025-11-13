from pages.main_page import WikipediaMainPage
from pages.search_results_page import WikipediaSearchResultsPage


def test_wikipedia_search_shows_no_results_message(driver):
    query = "Земля12345"

    main_page = WikipediaMainPage(driver)
    main_page.open_main()
    main_page.search(query)

    results_page = WikipediaSearchResultsPage(driver)
    assert results_page.has_no_results_message(), (
        "Ожидалось сообщение о том, что статья отсутствует в результатах поиска "
        f"для запроса «{query}», но оно не было найдено."
    )

