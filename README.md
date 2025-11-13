# Wikipedia Atmosphere Test

## Требования
- Python 3.10 или новее
- Google Chrome

## Установка зависимостей
```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

## Запуск положительного теста
```bash
pytest tests/test_wikipedia_atmosphere.py -k test_wikipedia_oxygen_content_is_expected -s
```

Ключ `-s` позволяет увидеть вывод с результатом теста («Пройдено» или «Не пройдено»).

## Запуск негативного теста
Тест проверяет, что при поиске несуществующего запроса Wikipedia показывает сообщение об отсутствии статьи.
```bash
pytest tests/test_wikipedia_negative.py -s
```

