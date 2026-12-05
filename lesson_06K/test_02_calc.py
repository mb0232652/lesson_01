from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


def test_02_calc():
    driver = webdriver.Chrome()
    driver.maximize_window()
    driver.get("https://bonigarcia.dev/selenium-webdriver-java/slow-calculator.html"
               )
    wait = WebDriverWait(driver, 45)
    wait.until(EC.visibility_of_element_located((By.ID, "delay"))).clear()
    wait.until(EC.visibility_of_element_located
               ((By.ID, "delay"))).send_keys("45")
    field_value = driver.find_element(By.ID, "delay").get_attribute("value")
    assert field_value == "45"
    button_7 = wait.until(EC.visibility_of_element_located
                          ((By.XPATH, '//span[text()="7"]')))
    button_7.click()
    button_plus = wait.until(EC.visibility_of_element_located
                             ((By.XPATH, '//span[text()="+"]')))
    button_plus.click()
    button_8 = wait.until(EC.visibility_of_element_located
                          ((By.XPATH, '//span[text()="8"]')))
    button_8.click()
    button_ravno = wait.until(EC.visibility_of_element_located
                              ((By.XPATH, '//span[text()="="]')))
    button_ravno.click()

    wait = WebDriverWait(driver, 50)
    result = wait.until(EC.text_to_be_present_in_element
                        ((By.CLASS_NAME, "screen"), "15"))
    assert result is True
    driver. quit()
