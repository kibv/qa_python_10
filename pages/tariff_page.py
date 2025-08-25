import allure
from locators import MainPageLocators as L
from pages.base_page import BasePage


class TariffPage(BasePage):

    @allure.step('Определить все доступные тарифы')
    def fetch_all_tariffs(self):
        self.find_element_with_wait(L.TARIFF_WORK_ACTIVE)
        return self.find_elements(L.TARIFFS_LOCATOR)

    @allure.step('Извлечь названия всех тарифов на странице')
    def fetch_tariff_names(self):
        tariffs = self.fetch_all_tariffs()
        tariff_names = [tariff.text for tariff in tariffs]
        return tariff_names

    @allure.step('Проверить видимость всех опций тарифов')
    def verify_tariff_options_block(self):
        tariff_options = self.get_tariff_option_elements()
        return all(element.is_displayed() for element in tariff_options)

    @allure.step('Собрать все элементы опций тарифов')
    def get_tariff_option_elements(self):
        return [
            self.find_element_with_wait(L.PHONE_LOCATOR),
            self.find_element_with_wait(L.PAYMENT_METHOD_LOCATOR),
            self.find_element_with_wait(L.COMMENT_LOCATOR),
            self.find_element_with_wait(L.REQUIREMENTS_LOCATOR)
        ]

    @allure.step('Выбрать тариф по названию')
    def select_tariff(self, tariff_name):
        tariffs = self.find_elements(L.TARIFFS_LOCATOR)
        for tariff in tariffs:
            if tariff.text == tariff_name:
                tariff.click()

    @allure.step('Навести курсор на значок информации о тарифе')
    def hover_tariff_info_icon(self):
        self.scroll_to_element(L.TARIFF_INFO_ACTIVE)

    @allure.step('Получить данные об активном тарифе и его описании')
    def fetch_active_tariff_info(self):
        tariff_name = self.get_text_from_element(L.LOCATOR_FOR_TESTING_ACTIVE_TARIFF)
        tariff_info = self.get_text_from_element(L.LOCATOR_FOR_TESTING_HOVER_TARIFF_INFO)
        tariff_desc = self.get_text_from_element(L.LOCATOR_FOR_TESTING_HOVER_TARIFF_DESCRIPTION)
        return tariff_name, tariff_info, tariff_desc

    @allure.step('Активировать чекбокс для столика под ноутбук')
    def toggle_laptop_table_option(self):
        self.click_to_element(L.CHECKBOX_TABLE_FOR_NOTEBOOK)

    @allure.step('Извлечь стоимость выбранного тарифа')
    def fetch_tariff_price(self):
        text = self.get_text_from_element(L.PRICE_WORK_TARIFF)
        return self.extract_numbers_with_regex(text)

    @allure.step('Получить текущий активный тариф')
    def get_current_tariff(self):
        return self.find_element_with_wait(L.TARIFF_WORK_ACTIVE)

    @allure.step('Нажать на раздел требований к заказу')
    def select_requirements(self):
        self.click_to_element(L.REQUIREMENTS_LOCATOR)