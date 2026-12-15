import allure
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.by import By
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.common.action_chains import ActionChains
from base.base_class import Base
from utilities.logger import Logger


class CartPage(Base):

    # Starters

    def __init__(self, driver):
        super().__init__(driver)
        self.actions = ActionChains(self.driver)

    # Locators

    cart_button = "//*[@id='cart-container']/a/div"
    cart_game_title = "//a[@class='mh-cart-order__title _productTitle_e8ouv_165']"
    cart_game_price = "(//div[@class='_productPriceCurrent_e8ouv_136'])[1]"
    total_price = "//*[@id='__nuxt']/div/div/div[2]/div[1]/div[2]/div/div[6]/div"
    games_amount = "//div[@class='mh-control-count__field fnt-bold-12']"
    increase_button = "//*[@id='__nuxt']/div/div/div[2]/div[1]/div[2]/div/div[5]/div/button[2]"
    decrease_button = "//*[@id='__nuxt']/div/div/div[2]/div[1]/div[2]/div/div[5]/div/button[1]"
    delete_game = "//button[@class='mh-cart-product__btn fnt-medium-14']"
    restore_game = ".mh-cart-order.is-removed .mh-removed-overlay button"
    restored_game_title = "//div[contains(@class, 'mh-cart-order') and not(contains(@class, 'is-removed'))]//a[@class='mh-cart-order__title _productTitle_e8ouv_165']"
    no_reg_checkout_button = "//*[@id='__nuxt']/div/div/div[2]/div[2]/div/div[5]/div[2]/button"

    # Getters

    def get_cart_button(self):
        return WebDriverWait(self.driver, 30).until(
            EC.element_to_be_clickable((By.XPATH, self.cart_button)))

    def get_cart_game_title(self):
        return WebDriverWait(self.driver, 30).until(
            EC.element_to_be_clickable((By.XPATH, self.cart_game_title))).text

    def get_cart_game_price(self):
        return int(WebDriverWait(self.driver, 30).until(
            EC.visibility_of_element_located((By.XPATH, self.cart_game_price))
        ).text.replace("₽", "").replace(" ", "").strip())

    def get_total_price(self):
        return int(WebDriverWait(self.driver, 30).until(
            EC.visibility_of_element_located((By.XPATH, self.total_price))
        ).text.replace("₽", "").replace(" ", "").strip())

    def get_games_amount(self):
        return int(WebDriverWait(self.driver, 30).until(
            EC.visibility_of_element_located((By.XPATH, self.games_amount))
        ).text.replace("₽", "").replace(" ", "").strip())

    def get_increase_button(self):
        return WebDriverWait(self.driver, 30).until(
            EC.element_to_be_clickable((By.XPATH, self.increase_button)))

    def get_decrease_button(self):
        return WebDriverWait(self.driver, 30).until(
            EC.element_to_be_clickable((By.XPATH, self.decrease_button)))

    def get_delete_game(self):
        return WebDriverWait(self.driver, 30).until(
            EC.element_to_be_clickable((By.XPATH, self.delete_game)))

    def get_restore_game(self):
        return WebDriverWait(self.driver, 5).until(
            EC.element_to_be_clickable((By.CSS_SELECTOR, self.restore_game))
        )

    def get_restored_game_title(self):
        return WebDriverWait(self.driver, 10).until(
            EC.visibility_of_element_located((By.XPATH, self.restored_game_title))
        ).text

    def get_no_reg_checkout_button(self):
        return WebDriverWait(self.driver, 30).until(
            EC.element_to_be_clickable((By.XPATH, self.no_reg_checkout_button))
        )

    # Actions

    def click_cart_button(self):
        self.get_cart_button().click()
        print("Click Cart Button")

    def click_increase_button(self):
        self.get_increase_button().click()
        print("Click Increase Button")

    def click_decrease_button(self):
        self.get_decrease_button().click()
        print("Click Decrease Button")

    def click_delete_game(self):
        self.get_delete_game().click()
        print("Click Delete Game")

    def click_restore_game(self):
        button = self.get_restore_game()

        self.driver.execute_script("arguments[0].click();", button)

        print("Click Restore Game")

    def click_no_reg_checkout_button(self):
        self.get_no_reg_checkout_button().click()
        print("Click No Registration Checkout Button")

    # Methods

    def open_cart(self):
        with allure.step("open cart"):
            Logger.add_start_step(method='open_cart')
            self.click_cart_button()
            Logger.add_end_step(url=self.get_current_url(), method='open_cart')

    def go_to_checkout(self):
        with allure.step("go to checkout"):
            Logger.add_start_step(method='go_to_checkout')
            self.click_no_reg_checkout_button()
            Logger.add_end_step(url=self.get_current_url(), method='go_to_checkout')