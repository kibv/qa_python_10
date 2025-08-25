import allure
import pytest
from pages.order_taxi_page import OrderTaxiPage
from pages.tariff_page import TariffPage
from data import Data
from pages.route_page import RoutePage


@allure.title("Оформление заказов такси")
class TestTaxiOrder:
    @allure.title("Проверка экрана ожидания такси и его компонентов")
    def test_taxi_waiting_screen(self, driver):
        nav_page = RoutePage(driver)
        nav_page.set_route(Data.FIRST_ADDRESS, Data.SECOND_ADDRESS)
        nav_page = RoutePage(driver)
        nav_page.request_taxi()
        pricing_page = TariffPage(driver)
        pricing_page.select_requirements()
        pricing_page.toggle_laptop_table_option()
        pricing_page.toggle_laptop_table_option()
        taxi_page = OrderTaxiPage(driver)
        taxi_page.submit_phone_and_order()
        header, timer_visible, close_btn_visible, details_btn_visible = taxi_page.verify_waiting_screen()
        assert header == Data.FIND_CAR and timer_visible and close_btn_visible and details_btn_visible

    @allure.title("Проверка экрана завершённого заказа и его элементов")
    def test_completed_order_screen(self, driver):
        nav_page = RoutePage(driver)
        nav_page.set_route(Data.FIRST_ADDRESS, Data.SECOND_ADDRESS)
        nav_page = RoutePage(driver)
        nav_page.request_taxi()
        taxi_page = OrderTaxiPage(driver)
        taxi_page.submit_phone_and_order()
        taxi_page.await_timer_completion()
        header, vehicle_num, vehicle_img, driver_img, rating_text, driver_name_visible, close_btn_visible, details_btn_visible = taxi_page.verify_completed_order_screen()
        assert Data.TEXT_FIND_CAR in header and vehicle_num and vehicle_img and driver_img and rating_text == Data.RATING and driver_name_visible and close_btn_visible and details_btn_visible

    @allure.title("Проверка соответствия стоимости на страницах тарифа и заказа")
    def test_price_consistency(self, driver):
        nav_page = RoutePage(driver)
        nav_page.set_route(Data.FIRST_ADDRESS, Data.SECOND_ADDRESS)
        nav_page = RoutePage(driver)
        nav_page.request_taxi()
        pricing_page = TariffPage(driver)
        tariff_price = pricing_page.fetch_tariff_price()
        taxi_page = OrderTaxiPage(driver)
        taxi_page.submit_phone_and_order()
        taxi_page.await_timer_completion()
        taxi_page.view_order_details()
        order_price = taxi_page.fetch_order_details_price()
        assert tariff_price == order_price

    @allure.title("Проверка функциональности кнопки отмены заказа")
    @pytest.mark.xfail(reason="Баг с неработающей кнопкой Отменить на экране заказа такси")
    def test_cancel_order(self, driver):
        nav_page = RoutePage(driver)
        nav_page.set_route(Data.FIRST_ADDRESS, Data.SECOND_ADDRESS)
        nav_page = RoutePage(driver)
        nav_page.request_taxi()
        taxi_page = OrderTaxiPage(driver)
        taxi_page.submit_phone_and_order()
        taxi_page.await_timer_completion()
        taxi_page.cancel_order()
        assert not taxi_page.is_cancel_button_visible()
