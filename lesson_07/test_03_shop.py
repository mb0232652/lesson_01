from shop_page import ShopPage
from selenium import webdriver


def test_03_shop():
    driver = webdriver.Firefox()
    driver.maximize_window()
    page = ShopPage(driver)

    page.open_shop_page()
    page.login("standard_user", "secret_sauce")
    page.click_labs_backpack()
    page.click_labs_bolt()
    page.click_labs_onesie()
    page.click_cart_link()
    page.click_checkout()
    page.enter_info("Иван", "Иванов", "123456")
    page.click_continue()
    total = page.get_total_text()
    assert total == "Total: $58.29"
    page.click_finish()

    driver.quit()
