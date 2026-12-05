from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


def test_03_shop():
    driver = webdriver.Firefox()
    driver.maximize_window()
    driver.get("https://www.saucedemo.com/inventory.html")
    wait = WebDriverWait(driver, 20)

    wait.until(EC.visibility_of_element_located
               ((By.ID, "user-name"))).clear()
    wait.until(EC.visibility_of_element_located
               ((By.ID, "user-name"))).send_keys("standard_user")
    field_value = driver.find_element(By.ID, "user-name"
                                      ).get_attribute("value")
    assert field_value == "standard_user"
    wait.until(EC.visibility_of_element_located
               ((By.ID, "password"))).clear()
    wait.until(EC.visibility_of_element_located
               ((By.ID, "password"))).send_keys("secret_sauce")
    field_value = driver.find_element(By.ID, "password"
                                      ).get_attribute("value")
    assert field_value == "secret_sauce"
    wait.until(EC.visibility_of_element_located
               ((By.ID, "login-button"))).click()
    wait.until(EC.visibility_of_element_located
               ((By.ID, "add-to-cart-sauce-labs-backpack"))).click()
    wait.until(EC.visibility_of_element_located
               ((By.ID, "add-to-cart-sauce-labs-bolt-t-shirt"))).click()
    wait.until(EC.visibility_of_element_located
               ((By.ID, "add-to-cart-sauce-labs-onesie"))).click()
    wait.until(EC.visibility_of_element_located
               ((By.CLASS_NAME, "shopping_cart_link"))).click()
    wait.until(EC.visibility_of_element_located
               ((By.ID, "checkout"))).click()
    wait.until(EC.visibility_of_element_located
               ((By.ID, "first-name"))).clear()
    wait.until(EC.visibility_of_element_located
               ((By.ID, "first-name"))).send_keys("Иванов")
    field_value = driver.find_element(By.ID, "first-name"
                                      ).get_attribute("value")
    assert field_value == "Иванов"
    wait.until(EC.visibility_of_element_located
               ((By.ID, "last-name"))).clear()
    wait.until(EC.visibility_of_element_located
               ((By.ID, "last-name"))).send_keys("Иван")
    field_value = driver.find_element(By.ID, "last-name"
                                      ).get_attribute("value")
    assert field_value == "Иван"
    wait.until(EC.visibility_of_element_located
               ((By.ID, "postal-code"))).clear()
    wait.until(EC.visibility_of_element_located
               ((By.ID, "postal-code"))).send_keys("655050")
    wait.until(EC.text_to_be_present_in_element_value
               ((By.ID, "postal-code"), "655050"))
    field_value = driver.find_element(By.ID, "postal-code"
                                      ).get_attribute("value")
    assert field_value == "655050"
    wait.until(EC.visibility_of_element_located
               ((By.ID, "continue"))).click()
    total_element = wait.until(EC.visibility_of_element_located
                               ((By.CLASS_NAME, "summary_total_label")))
    sum_total = total_element.text
    assert "$58.29" in sum_total
    wait.until(EC.visibility_of_element_located
               ((By.ID, "finish"))).click()
    driver.quit()
