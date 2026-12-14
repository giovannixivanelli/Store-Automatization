from pages.cart_page import CartPage
from pages.catalog_page import CatalogPage
from pages.contacts_page import ContactsPage
from pages.delivery_page import DeliveryPage
from pages.game_page import GamePage
import time


def test_contacts(driver):
    catalog = CatalogPage(driver)
    catalog.select_game()

    game = GamePage(driver)
    game_title = game.get_game_title()
    game_price = game.get_game_price()
    game.buy_game()

    cart = CartPage(driver)
    cart.open_cart()
    cart_game_title = cart.get_cart_game_title()
    cart_game_price = cart.get_cart_game_price()

    assert game_title == cart_game_title
    print("Title Is Correct")
    assert game_price == cart_game_price
    print("Price Is Correct")

    cart.click_increase_button()
    games_amount = cart.get_games_amount()
    assert games_amount == 2
    print("Games Amount After Increasing Is Correct")

    time.sleep(3)

    price_to_pay = cart.get_total_price()
    assert price_to_pay == game_price * 2
    print("Price After Increasing Is Correct")

    cart.click_decrease_button()
    decreased_amount = cart.get_games_amount()
    assert decreased_amount == 1
    print("Games Amount After Decreasing Is Correct")

    time.sleep(3)

    price_to_pay = cart.get_total_price()
    assert price_to_pay == game_price
    print("Price After Decreasing Is Correct")

    cart.click_delete_game()
    print("Game Deleted")
    cart.click_restore_game()

    restored_game_title = cart.get_restored_game_title()

    assert restored_game_title == game_title
    print("Game Restored")

    cart.go_to_checkout()

    delivery = DeliveryPage(driver)
    delivery.select_courier_delivery()

    contacts = ContactsPage(driver)
    contacts.select_contacts()