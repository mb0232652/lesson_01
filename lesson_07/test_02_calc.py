from calc_page import CalcPage
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


def test_02_calc():
    driver = webdriver.Chrome()
    driver.maximize_window()
    # создать объект страницы
    page = CalcPage(driver)
    # вызвать методы
    page.open_calc_page()
    page.update_calc("45")
    page.click_button_7()
    page.click_button_plus()
    page.click_button_8()
    page.click_button_ravno()

    wait = WebDriverWait(driver, 50)

    result = wait.until(EC.text_to_be_present_in_element
                        ((By.CLASS_NAME, "screen"), "15"))
    assert result is True
    driver. quit()
