from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


class ShopPage:
    USER_NAME = (By.ID, "user-name")
    PASSWORD = (By.ID, "password")
    LOGIN_BUTTON = (By.ID, "login-button")
    LABS_BACKPACK = (By.ID, "add-to-cart-sauce-labs-backpack")
    LABS_BOLT = (By.ID, "add-to-cart-sauce-labs-bolt-t-shirt")
    LABS_ONESIE = (By.ID, "add-to-cart-sauce-labs-onesie")
    CART_LINK = (By.CLASS_NAME, "shopping_cart_link")
    CHECKOUT = (By.ID, "checkout")
    FIRST_NAME = (By.ID, "first-name")
    LAST_NAME = (By.ID, "last-name")
    POSTAL_CODE = (By.ID, "postal-code")
    CONTINUE = (By.ID, "continue")
    TOTAL = (By.CLASS_NAME, "summary_total_label")
    FINISH = (By.ID, "finish")

    def __init__(self, driver,
                 url="https://www.saucedemo.com/inventory.html"):
        self.driver = driver
        self.url = url
        self.wait = WebDriverWait(self.driver, 15)

    def open_shop_page(self):
        self.driver.get(self.url)

    def login(self, username, password):
        # ввести логин
        self.wait.until(EC.visibility_of_element_located(self.USER_NAME)
                        ).clear()
        self.wait.until(EC.visibility_of_element_located(self.USER_NAME)
                        ).send_keys(username)
        # ввести пароль
        self.wait.until(EC.visibility_of_element_located
                        (self.PASSWORD)).clear()
        self.wait.until(EC.visibility_of_element_located
                        (self.PASSWORD)).send_keys(password)
        # кнопка логин
        self.wait.until(EC.visibility_of_element_located
                        (self.LOGIN_BUTTON)).click()

    # кнопки товаров добавления
    def click_labs_backpack(self):
        self.wait.until(EC.visibility_of_element_located
                        (self.LABS_BACKPACK)).click()

    def click_labs_bolt(self):
        self.wait.until(EC.visibility_of_element_located
                        (self.LABS_BOLT)).click()

    def click_labs_onesie(self):
        self.wait.until(EC.visibility_of_element_located
                        (self.LABS_ONESIE)).click()

    def click_cart_link(self):
        self.wait.until(EC.visibility_of_element_located
                        (self.CART_LINK)).click()

    def click_checkout(self):
        self.wait.until(EC.visibility_of_element_located
                        (self.CHECKOUT)).click()

    # заполняем информацию о покупателе
    def enter_info(self, firstname, lastname, postalcode):
        self.wait.until(EC.visibility_of_element_located
                        (self.FIRST_NAME)).clear()
        self.wait.until(EC.visibility_of_element_located
                        (self.FIRST_NAME)).send_keys(firstname)
        self.wait.until(EC.visibility_of_element_located
                        (self.LAST_NAME)).clear()
        self.wait.until(EC.visibility_of_element_located
                        (self.LAST_NAME)).send_keys(lastname)
        self.wait.until(EC.visibility_of_element_located
                        (self.POSTAL_CODE)).clear()
        self.wait.until(EC.visibility_of_element_located
                        (self.POSTAL_CODE)).send_keys(postalcode)

    def click_continue(self):
        self.wait.until(EC.visibility_of_element_located(self.CONTINUE)
                        ).click()

    # сумма для опплаты
    def get_total_text(self):
        element = self.wait.until(EC.visibility_of_element_located(self.TOTAL))
        return element.text

    # кнопка финиш
    def click_finish(self):
        self.wait.until(EC.visibility_of_element_located(self.FINISH)).click()
