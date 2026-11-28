
# Тест 1. Ожидание динамической загрузки данных
# Создайте файл test_lesson06_task1.py.
# Шаги
# Откройте страницу https://the-internet.herokuapp.com/dynamic_loading/2.#Найдите и нажмите на кнопку Start.
# Дождитесь появления текста Hello World!
# Сделайте скриншот страницы.
# Проверьте, что появившийся текст равен Hello World!

from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


def test_dinamic_loading():
    driver = webdriver.Chrome()
    driver.maximize_window()
    driver.get("https://the-internet.herokuapp.com/dynamic_loading/2")
    wait = WebDriverWait(driver, 15)
    contact_button = wait.until(EC.presence_of_element_located((By.CSS_SELECTOR, "#start button")))

    print(contact_button.get_attribute("font"))
    print(contact_button.text)

    contact_button.click()

    wait = WebDriverWait(driver, 10)
    wait.until(EC.visibility_of_element_located((By.ID, "finish")))
    finish_element = driver.find_element(By.ID, "finish")
    assert finish_element.text == "Hello World!"

    driver.save_screenshot("screenshots/skip-link.png")

    driver.quit()
