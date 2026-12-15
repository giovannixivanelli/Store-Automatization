
from selenium.webdriver import Keys
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.by import By
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.common.action_chains import ActionChains

from base.base_class import Base
from utilities.logger import Logger
import allure

class CatalogPage(Base):

    # Starters

    def __init__(self, driver):
        super().__init__(driver)
        self.actions = ActionChains(self.driver)
        self.wait = WebDriverWait(self.driver, 30)

    def open_main_page(self):
        print("Open Hobby Games")
        self.driver.get("https://hobbygames.ru/")

    # Locators

    accept_cookies = "//button[@class='btn btn-primary w-100 cookie-banner-accept']"
    catalog_button = "//div[@id='js-showDropdownNav']"
    table_games_category = "/html/body/div[2]/div[4]/div[2]/nav/div/div/div[4]/div[1]"
    family_games = "//a[@href='/semejnie-igri']"
    input_max_price = "//input[@name='price_to']"
    pop_mechanic_close = "//div[@class='popmechanic-close']"
    selected_age = "//label[@for='age8-12']"
    players_range = "//div[@id='players-range-slider']"
    game_duration = "//label[@for='time31-60']"
    selected_game = "//a[@href='/garri-potter-kubok-fakultetov']"
    product_loader = "//div[@class='product-content-loader__wrapper']"

    # Getters

    def get_accept_cookies(self):
        return self.wait.until(
            EC.element_to_be_clickable((By.XPATH, self.accept_cookies))
        )

    def get_catalog_button(self):
        return self.wait.until(
            EC.element_to_be_clickable((By.XPATH, self.catalog_button))
        )

    def get_table_games_category(self):
        return self.wait.until(
            EC.element_to_be_clickable((By.XPATH, self.table_games_category))
        )

    def get_family_games(self):
        return self.wait.until(
            EC.element_to_be_clickable((By.XPATH, self.family_games))
        )

    def get_input_max_price(self):
        return self.wait.until(
            EC.visibility_of_element_located((By.XPATH, self.input_max_price))
        )

    def get_product_loader(self):
        return self.wait.until(
            EC.invisibility_of_element_located((By.XPATH, self.product_loader))
        )

    def get_selected_age(self):
        return self.wait.until(
            EC.element_to_be_clickable((By.XPATH, self.selected_age))
        )

    def get_players_range(self):
        return self.wait.until(
            EC.visibility_of_element_located((By.XPATH, self.players_range))
        )

    def get_game_duration(self):
        return self.wait.until(
            EC.element_to_be_clickable((By.XPATH, self.game_duration))
        )

    def get_selected_game(self):
        return self.wait.until(
            EC.element_to_be_clickable((By.XPATH, self.selected_game))
        )

    # Actions

    def click_accept_cookies(self):
        self.get_accept_cookies().click()
        print("Click Accept Cookies")

    def click_catalog_button(self):
        self.get_catalog_button().click()
        print("Click Catalog Button")

    def click_table_games_category(self):
        self.get_table_games_category().click()
        print("Click Table Games Category")

    def click_family_games(self):
        self.get_family_games().click()
        print("Click Family Games Filter")

    def fill_input_max_price(self):
        self.get_input_max_price().send_keys(Keys.CONTROL + "a")
        self.get_input_max_price().send_keys(Keys.DELETE)
        self.get_input_max_price().send_keys("2000")
        print("Input Max Price to 2000")
        self.get_product_loader()

    def close_pop_mechanic(self):
        popup = self.driver.find_elements(By.XPATH, self.pop_mechanic_close)

        if popup and popup[0].is_displayed():
            popup[0].click()
            print("Close Pop Offer")

    def click_selected_age(self):
        self.get_product_loader()
        self.get_selected_age().click()
        print("Selected Age")
        self.get_product_loader()

    def click_players_range(self):
        self.get_product_loader()
        self.actions.click_and_hold(
            self.get_players_range()
        ).move_by_offset(50, 0).release().perform()
        print("Selected Players Range")
        self.get_product_loader()

    def click_game_duration(self):
        self.get_product_loader()
        self.get_game_duration().click()
        print("Selected Game Duration")
        self.get_product_loader()

    def page_up(self):
        self.driver.find_element(By.TAG_NAME, "body").send_keys(Keys.PAGE_UP)
        print("Press Page Up")

    def click_selected_game(self):
        self.close_pop_mechanic()

        game = self.get_selected_game()

        self.driver.execute_script(
            "arguments[0].scrollIntoView({block: 'center'});", game
        )

        game.click()
        print("Click Selected Game")

    # Methods

    def select_game(self):
        with allure.step("select game"):
            Logger.add_start_step(method='select_game')
            self.open_main_page()
            self.click_accept_cookies()
            self.close_pop_mechanic()
            self.click_catalog_button()
            self.click_table_games_category()
            self.click_family_games()
            self.fill_input_max_price()
            self.click_selected_age()
            self.click_players_range()
            self.click_game_duration()
            self.page_up()
            self.click_selected_game()
            Logger.add_end_step(url=self.get_current_url(),method='select_game')
