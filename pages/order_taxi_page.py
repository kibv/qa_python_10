import allure
from locators import MainPageLocators as L
from pages.base_page import BasePage


class OrderTaxiPage(BasePage):
    @allure.step('Нажать на кнопку для ввода номера и оформления заказа')
    def submit_phone_and_order(self):
        self.click_to_element(L.BUTTON_ENTER_NUMBER_ORDER)

    @allure.step('Проверить элементы на экране ожидания такси')
    def verify_waiting_screen(self):
        header = self.get_text_from_element(L.ORDER_HEADER_TITLE)
        timer_visible = self.find_element_with_wait(L.ORDER_HEADER_TIME).is_displayed()
        close_btn_visible = self.find_element_with_wait(L.BUTTON_CLOSE).is_displayed()
        details_btn_visible = self.find_element_with_wait(L.BUTTON_DETAILS).is_displayed()
        return header, timer_visible, close_btn_visible, details_btn_visible

    @allure.step('Дождаться завершения таймера')
    def await_timer_completion(self):
        self.waiting_element(L.CAR_NUMBER)

    @allure.step('Проверить элементы на экране назначенного такси')
    def verify_completed_order_screen(self):
        header = self.get_text_from_element(L.ORDER_HEADER_TITLE)
        vehicle_num = self.find_element_with_wait(L.CAR_NUMBER).is_displayed()
        vehicle_img = self.find_element_with_wait(L.CAR_PICTURE).is_displayed()
        driver_img = self.find_element_with_wait(L.DRIVER_PICTURE).is_displayed()
        rating_text = self.get_text_from_element(L.RATING)
        driver_name_visible = self.find_element_with_wait(L.DRIVER_NAME).is_displayed()
        close_btn_visible = self.find_element_with_wait(L.BUTTON_CLOSE).is_displayed()
        details_btn_visible = self.find_element_with_wait(L.BUTTON_DETAILS).is_displayed()
        return header, vehicle_num, vehicle_img, driver_img, rating_text, driver_name_visible, close_btn_visible, details_btn_visible

    @allure.step('Извлечь стоимость из раздела деталей заказа')
    def fetch_order_details_price(self):
        text = self.get_text_from_element(L.DETAILS_PRICE)
        return self.extract_numbers_with_regex(text)

    @allure.step('Открыть раздел деталей заказа')
    def view_order_details(self):
        self.click_to_element(L.BUTTON_DETAILS)

    @allure.step('Нажать на кнопку отмены заказа')
    def cancel_order(self):
        self.click_to_element(L.BUTTON_CLOSE)

    @allure.step('Проверить видимость кнопки отмены')
    def is_cancel_button_visible(self):
        return self.find_element_with_wait(L.BUTTON_CLOSE).is_displayed()