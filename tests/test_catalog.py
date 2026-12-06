from pages.catalog_page import CatalogPage


def test_open_main_page(driver):
    catalog = CatalogPage(driver)
    catalog.select_game()

