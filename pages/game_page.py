import allure
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.by import By
from selenium.webdriver.support.wait import WebDriverWait

from base.base_class import Base
from utilities.logger import Logger


class GamePage(Base):

    # Starters

    def __init__(self, driver):
        super().__init__(driver)

    # Locators

    buy_button = "/html/body/div[3]/div/aside/div[1]/div[1]/div/div[3]/div/div[1]/button"
    game_title = "/html/body/div[2]/div/div[4]/div[4]/div[2]/div[1]/div/h1"
    game_price = "/html/body/div[3]/div/aside/div[1]/div[1]/div/div[2]/div[1]/div"

    # Getters

    def get_buy_button(self):
        return WebDriverWait(self.driver, 30).until(
            EC.element_to_be_clickable((By.XPATH, self.buy_button)))

    def get_game_title(self):
        return WebDriverWait(self.driver, 30).until(
            EC.visibility_of_element_located((By.XPATH, self.game_title))).text

    def get_game_price(self):
        return int(WebDriverWait(self.driver, 30).until(
            EC.visibility_of_element_located((By.XPATH, self.game_price))
        ).text.replace("₽", "").replace(" ", "").strip())

    # Actions

    def click_buy_button(self):
        self.get_buy_button().click()
        print("Click Buy Button")

    # Methods

    def buy_game(self):
        with allure.step("buy game"):
            Logger.add_start_step(method='buy_game')
            self.click_buy_button()
            Logger.add_end_step(url=self.get_current_url(), method='buy_game')
