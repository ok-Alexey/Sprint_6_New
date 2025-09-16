from pages.base_page import BasePage
from locators.locators_for_dzen_page import DzenPageLocators
import allure
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.wait import WebDriverWait

class DzenPage(BasePage):

    @allure.step('Проверка отображения кнопки "Главная" на странице "Дзен"')
    def check_element_main_button(self):
        self.find_and_wait_locator(DzenPageLocators.main_button_dzen)
        return self.check_element(DzenPageLocators.main_button_dzen)  # return WebDriverWait(self.driver, 5).until(EC.presence_of_element_located(DzenPageLocators.main_button_dzen)) 