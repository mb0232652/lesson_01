# Тест 2. Работа с cookie
# Предварительные шаги
# Создано два аккаунта на https://gitflic.ru/.
# Шаги
# Откройте страницу https://gitflic.ru/.
# Установите cookie пользователя 1.
# Обновите страницу.
# Перейдите на страницу пользователя 1.
# Сохраните текущий URL.
# Разлогиньтесь (очистите куки).
# Установите cookie пользователя 2.
# Обновите страницу.
# Перейдите на страницу пользователя 2.
# Сохраните текущий URL.
# Проверьте, что URL для пользователя 1 и пользователя 2 различают

from selenium import webdriver


def test_session_storage_auth():
    driver = webdriver.Chrome()
    driver.maximize_window()
    driver.get("https://gitflic.ru/")
    driver.delete_all_cookies()  # очистка старых кук

# Добавляем cookie с токеном авторизации
    driver.add_cookie({
        "name": "SESSION",
        "value": "NDM5ZDk1OGYtZDdjZS00YjBlLTlhMDAtODRiOThkNTY3YTUy",
        "domain": "gitflic.ru"})
# Добавляем cookie
    driver.add_cookie({
        "name": "cookiesAccepted",
        "value": "true",
        "domain": "gitflic.ru"})

# Обновляем страницу
    driver.refresh()

# Переход на страницу пользователя 1
    driver.get("https://gitflic.ru/user/marib")

# Сохранение текущего URL
    url_user1 = driver.current_url
    print(f"URL пользователя 1: {url_user1}")
    # print(f"URL: {url}") так выдаёт ошибку


# авторизация, переход в личный  кабинет
    driver.get("https://gitflic.ru/user/marib")
    url = driver.execute_script("return window.location.href;")
    assert "marib" in url


# Удаляем все cookies (выходим из аккаунта)
    driver.delete_all_cookies()

# Обновляем страницу
    driver.refresh()
    driver.add_cookie({
        "name": "SESSION",
        "value": "NDkwZDE5ZjYtNzI5Yy00NjFhLWJiNDYtNGUxNGZlOTAwOTNj",
        "domain": "gitflic.ru"})
# Добавляем cookie
    driver.add_cookie({
        "name": "cookiesAccepted",
        "value": "true",
        "domain": "gitflic.ru"})

# Обновляем страницу
    driver.refresh()

    driver.get("https://gitflic.ru/user/xoziaka")
    url_user2 = driver.current_url
    print(f"URL пользователя 2: {url_user2}")

# ПРОВЕРКА (ASSERT) --- URL различаются
    assert url_user1 != url_user2, "Ошибка! URL пользователей совпадают."
    print("Успех! URL различаются.")


# авторизация другого пользователя+преход в его кабинет
    driver.get("https://gitflic.ru/user/xoziaka")


# Удаляем все cookies (выходим из аккаунта)
    driver.delete_all_cookies()


# Обновляем страницу
    driver.refresh()

    driver.quit()

