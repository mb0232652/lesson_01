from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


# Создать атрибуты класса для каждого локатора
# ВНИМАНИЕ: локаторы хранятся как кортежи (тип локатора, значение)
# Это удобно, потому что метод find_element принимает именно такой формат
class CalcPage:
    POLE_DELAY = (By.ID, "delay")
    BUTTON_7 = (By.XPATH, '//span[text()="7"]')
    BUTTON_PLUS = (By.XPATH, '//span[text()="+"]')
    BUTTON_8 = (By.XPATH, '//span[text()="8"]')
    BUTTON_RAVNO = (By.XPATH, '//span[text()="="]')
    SCREEN = (By.CLASS_NAME, "screen")

    def __init__(self, driver,
                 url="https://bonigarcia.dev/selenium-webdriver-java/"
                     "slow-calculator.html"):
        self.driver = driver
        self.url = url
        self.wait = WebDriverWait(self.driver, 45)

        # метод открыть станицу
    def open_calc_page(self):
        self.driver.get(self.url)

    def update_calc(self, seconds):
        self.wait.until(EC.presence_of_element_located((self.POLE_DELAY
                                                        ))).clear()
        self.wait.until(EC.presence_of_element_located((self.POLE_DELAY
                                                        ))).send_keys(seconds)

    def click_button_7(self):
        button_7 = self.wait.until(EC.presence_of_element_located(
                self.BUTTON_7))
        button_7.click()

    def click_button_plus(self):
        button_plus = self.wait.until(EC.presence_of_element_located(
                self.BUTTON_PLUS))
        button_plus.click()

    def click_button_8(self):
        button_8 = self.wait.until(EC.presence_of_element_located(
                self.BUTTON_8))
        button_8.click()

    def click_button_ravno(self):
        button_ravno = self.wait.until(EC.presence_of_element_located(
                self.BUTTON_RAVNO))
        button_ravno.click()

    def ge_result_text(self):
        screen = self.wait.until(EC.presence_of_element_located(self.SCREEN))
        return screen.text
