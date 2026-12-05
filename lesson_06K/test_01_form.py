from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


def test_01_form():
    driver = webdriver.Edge()
    driver.maximize_window()
    driver.get("https://bonigarcia.dev/selenium-webdriver-java/data-types.html"
               )
    wait = WebDriverWait(driver, 15)
    wait.until(EC.visibility_of_element_located((By.NAME, "first-name"))
               ).send_keys("Иван")
    field_value = driver.find_element(By.NAME, "first-name"
                                      ).get_attribute("value")
    assert field_value == "Иван"
    wait.until(EC.visibility_of_element_located((By.NAME, "last-name"))
               ).send_keys("Петров")
    field_value = driver.find_element(By.NAME, "last-name"
                                      ).get_attribute("value")
    assert field_value == "Петров"
    wait.until(EC.visibility_of_element_located((By.NAME, "address"))
               ).send_keys("Ленина, 55-3")
    field_value = driver.find_element(By.NAME, "address"
                                      ).get_attribute("value")
    assert field_value == "Ленина, 55-3"
    wait.until(EC.visibility_of_element_located((By.NAME, "city"))
               ).send_keys("Москва")
    field_value = driver.find_element(By.NAME, "city").get_attribute("value")
    assert field_value == "Москва"
    wait.until(EC.visibility_of_element_located((By.NAME, "country"))
               ).send_keys("Россия")
    field_value = driver.find_element(By.NAME, "country"
                                      ).get_attribute("value")
    assert field_value == "Россия"
    wait.until(EC.visibility_of_element_located((By.NAME, "e-mail"))
               ).send_keys("test@skypro.com")
    field_value = driver.find_element(By.NAME, "e-mail").get_attribute("value")
    assert field_value == "test@skypro.com"
    wait.until(EC.visibility_of_element_located((By.NAME, "phone"))
               ).send_keys("+7985899998787")
    field_value = driver.find_element(By.NAME, "phone").get_attribute("value")
    assert field_value == "+7985899998787"
    wait.until(EC.visibility_of_element_located((By.NAME, "job-position"))
               ).send_keys("QA")
    field_value = driver.find_element(By.NAME, "job-position"
                                      ).get_attribute("value")
    assert field_value == "QA"
    wait.until(EC.visibility_of_element_located((By.NAME, "company"))
               ).send_keys("SkyPro")
    field_value = driver.find_element(By.NAME, "company"
                                      ).get_attribute("value")
    assert field_value == "SkyPro"
    grey_button = wait.until(EC.presence_of_element_located
                             ((By.XPATH, '//button[text()="Submit"]')))
    grey_button.click()
    green_pole = ["first-name", "last-name", "address", "city", "country",
                  "e-mail", "phone", "job-position", "company"]
    for pole in green_pole:
        element = wait.until(EC.visibility_of_element_located((By.ID, pole)))
        element_class = element.get_attribute("class")
        assert "alert-success" in element_class
    zip_error = driver.find_element(By.ID, "zip-code")
    assert zip_error.text == "N/A"

    driver. quit()
