# QA Practice Autotests — Zelepukin Roman V.

Проект UI-автотестов для сайта [qa-practice.com](https://www.qa-practice.com/).
Написан на Python с использованием Pytest и Playwright.


Установка и запуск:
Клонировать репозиторий
git clone https://github.com/Dobrijkot93/QA-practice-autotests-Zelepukin-Roman-V.git
Переход в деректорию 
cd QA-practice-autotests-Zelepukin-Roman-V 

2.Создать виртуальное окружение и установить зависимости
python -m venv .venv
pip install -r requirements.txt

3.Установить браузер для Playwright
playwright install chromium

4.Запустить тесты
pytest --headed
