import allure
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.by import By
from selenium.webdriver.support.wait import WebDriverWait

from base.base_class import Base
from utilities.logger import Logger


class ContactsPage(Base):

    # Starters

    def __init__(self, driver):
        super().__init__(driver)

    # Locators

    next_step = "//div[@class='mh-page-cart-basket-top-col']"
    input_first_name = "//input[@name='first-name']"
    input_last_name = "//input[@name='last-name']"
    input_patronymic_name = "//input[@name='patronymic']"
    input_phone = "//input[@name='phone']"
    input_email = "//input[@name='email']"
    accept_offer = "//input[@name='accept-oferta']/following-sibling::div"
    accept_policy = "//input[@name='accept-policy']/following-sibling::div"
    captcha = "//input[@id='js-button']"
    loader = "//div[contains(@class, 'mh-positioned-loader')]"
    first_name = "Ivan"
    last_name = "Ivanov"
    patronymic_name = "Ivanovich"
    phone = "9001231224"
    email = "ivan@ya.ru"

    # Getters

    def get_next_step(self):
        return WebDriverWait(self.driver, 30).until(
            EC.element_to_be_clickable((By.XPATH, self.next_step)))

    def get_input_first_name(self):
        return WebDriverWait(self.driver, 30).until(
            EC.visibility_of_element_located((By.XPATH, self.input_first_name)))

    def get_input_last_name(self):
        return WebDriverWait(self.driver, 30).until(
            EC.visibility_of_element_located((By.XPATH, self.input_last_name)))

    def get_input_patronymic_name(self):
        return WebDriverWait(self.driver, 30).until(
            EC.visibility_of_element_located((By.XPATH, self.input_patronymic_name)))

    def get_phone(self):
        return WebDriverWait(self.driver, 30).until(
            EC.visibility_of_element_located((By.XPATH, self.input_phone)))

    def get_email(self):
        return WebDriverWait(self.driver, 30).until(
            EC.visibility_of_element_located((By.XPATH, self.input_email)))

    def get_accept_offer(self):
        return WebDriverWait(self.driver, 30).until(
            EC.element_to_be_clickable((By.XPATH, self.accept_offer)))

    def get_accept_policy(self):
        return WebDriverWait(self.driver, 30).until(
            EC.element_to_be_clickable((By.XPATH, self.accept_policy)))

    def get_captcha(self):
        return WebDriverWait(self.driver, 30).until(
            EC.element_to_be_clickable((By.XPATH, self.captcha)))

    def get_loader(self):
        return WebDriverWait(self.driver, 30).until(
            EC.invisibility_of_element_located((By.XPATH, self.loader))
        )

    # Actions

    def click_next_step(self):
        self.get_loader()
        self.get_next_step().click()
        print("Click Next Step")

    def fill_input_first_name(self):
        self.get_input_first_name().send_keys(self.first_name)
        print("Input First Name")

    def fill_input_last_name(self):
        self.get_input_last_name().send_keys(self.last_name)
        print("Input Last Name")

    def fill_input_patronymic_name(self):
        self.get_input_patronymic_name().send_keys(self.patronymic_name)
        print("Input Patronymic Name")

    def fill_phone_number(self):
        self.get_phone().send_keys(self.phone)
        print("Input Phone Number")

    def fill_email(self):
        self.get_email().send_keys(self.email)
        print("Input Email")

    def click_accept_offer(self):
        self.get_accept_offer().click()
        print("Click Accept Offer")

    def click_accept_policy(self):
        self.get_accept_policy().click()
        print("Click Accept Policy")

    def click_captcha(self):
        self.get_captcha().click()
        print("Click Captcha")

    # Methods

    def select_contacts(self):
        with allure.step("select contacts"):
            Logger.add_start_step(method='select_contacts')
            self.click_next_step()
            self.fill_input_first_name()
            self.fill_input_last_name()
            self.fill_input_patronymic_name()
            self.fill_phone_number()
            self.fill_email()
            self.click_accept_offer()
            self.click_accept_policy()
            # self.click_captcha()
            Logger.add_end_step(url=self.get_current_url(), method='select_contacts')


