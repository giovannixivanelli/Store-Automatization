import allure

from pages.catalog_page import CatalogPage
from pages.game_page import GamePage


@allure.description("Test Buy Game")
def test_buy_game(driver):
    catalog = CatalogPage(driver)
    catalog.select_game()

    game = GamePage(driver)
    game.buy_game()
