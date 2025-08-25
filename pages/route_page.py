import allure
from locators import MainPageLocators as L
from pages.base_page import BasePage
from data import BASE_URL


class RoutePage(BasePage):
    @allure.step('Ввести адрес отправления')
    def input_from_field(self, address):
        self.input_text(L.FIELD_FROM, address)

    @allure.step('Ввести адрес назначения')
    def input_to_field(self, address):
        self.input_text(L.FIELD_TO, address)

    @allure.step('Определить точки маршрута: начало и конец')
    def locate_route_points(self):
        self.find_element_with_wait(L.A_AND_B_LOCATORS)
        return self.find_elements(L.A_AND_B_LOCATORS)

    def set_route(self, from_address, to_address):
        self.open(BASE_URL)
        self.input_from_field(from_address)
        self.input_to_field(to_address)
        self.locate_route_points()

    @allure.step('Найти секцию маршрута')
    def locate_route_block(self):
        return self.find_element_with_wait(L.BLOCK_ROUTE)

    @allure.step('Выбрать режим Быстрый')
    def select_fast_mode(self):
        self.click_to_element(L.LOCATOR_FAST_MODE)

    @allure.step('Получить доступные типы транспорта')
    def locate_disabled_types(self):
        return self.find_elements(L.LOCATOR_TYPES_DISABLED)

    @allure.step('Нажать на кнопку заказа такси')
    def request_taxi(self):
        self.click_to_element(L.BUTTON_ORDER_TAXI)

    @allure.step('Проверить, отображается ли кнопка заказа такси')
    def is_order_taxi_button_visible(self):
        return self.find_element_with_wait(L.BUTTON_ORDER_TAXI).is_displayed()

    @allure.step('Проверить, отображается ли кнопка бронирования')
    def is_book_taxi_button_visible(self):
        return self.find_element_with_wait(L.BUTTON_BOOK_TAXI).is_displayed()

    @allure.step('Выбрать тип Драйв в режиме Свой')
    def select_custom_drive_type(self):
        self.click_to_element(L.SVOY_MODE_DRIVE_TYPE)

    @allure.step('Извлечь стоимость маршрута')
    def get_route_price(self):
        return self.get_text_from_element(L.LOCATOR_PRICE)

    @allure.step('Извлечь длительность поездки')
    def get_route_duration(self):
        return self.get_text_from_element(L.LOCATOR_DURATION)

    @allure.step('Получить название активного режима маршрута')
    def get_active_tab(self):
        return self.get_text_from_element(L.LOCATOR_ACTIVE_MODE)

    @allure.step('Переключиться на режим Оптимальный')
    def select_optimal_mode(self):
        self.click_to_element(L.LOCATOR_OPTIMAL_MODE)

    @allure.step('Переключиться на режим Свой')
    def select_custom_mode(self):
        self.click_to_element(L.LOCATOR_SVOY_MODE)