import allure
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.by import By
from selenium.webdriver.support.wait import WebDriverWait

from base.base_class import Base
from utilities.logger import Logger


class DeliveryPage(Base):

    # Starters

    def __init__(self, driver):
        super().__init__(driver)

    # Locators

    shippingButton = "//input[@value='pickupStore']"
    deliveryAddress = "//input[@name='delivery-address']"
    inputAddress = "ул Комсомольская, д 4"
    chooseHouse = "(//div[@class='mh-dropdown-list__item fnt-regular-14'])[1]"
    courierShipping = "//label[.//input[@value='courier']]"
    courierShippingMethod = "//label[.//input[@name='couriers-shipping-method-part-0' and @value='Yaroslavl']]"

    # Getters

    def get_shipping_button(self):
        return WebDriverWait(self.driver, 30).until(
            EC.element_to_be_clickable((By.XPATH, self.shippingButton)))

    def get_delivery_address(self):
        return WebDriverWait(self.driver, 30).until(
            EC.visibility_of_element_located((By.XPATH, self.deliveryAddress)))

    def get_choose_house(self):
        return WebDriverWait(self.driver, 30).until(
            EC.element_to_be_clickable((By.XPATH, self.chooseHouse)))

    def get_courier_shipping(self):
        return WebDriverWait(self.driver, 30).until(
            EC.element_to_be_clickable((By.XPATH, self.courierShipping)))

    def get_courier_shipping_method(self):
        return WebDriverWait(self.driver, 30).until(
            EC.element_to_be_clickable((By.XPATH, self.courierShippingMethod)))

    # Actions

    def click_shipping_button(self):
        self.get_shipping_button().click()
        print("Click Shipping Button")

    def fill_delivery_address(self):
        self.get_delivery_address().send_keys(self.inputAddress)
        print("Input Delivery Address")

    def click_choose_house(self):
        self.get_choose_house().click()
        print("Click Choose House")

    def click_courier_shipping(self):
        self.get_courier_shipping().click()
        print("Click Courier Shipping")

    def click_courier_shipping_method(self):
        self.get_courier_shipping_method().click()
        print("Click Courier Shipping Method")

    # Methods

    def select_courier_delivery(self):
        with allure.step("select courier delivery"):
            Logger.add_start_step(method='select_courier_delivery')
            self.click_courier_shipping()
            self.fill_delivery_address()
            self.click_choose_house()
            self.click_courier_shipping_method()
            Logger.add_end_step(url=self.get_current_url(), method='select_courier_delivery')

