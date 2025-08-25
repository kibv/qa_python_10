import allure
from pages.route_page import RoutePage
from data import Data


@allure.title("Тестирование маршрутов")
class TestRoutePage:
    @allure.title("Проверка отображения блока выбора маршрута")
    def test_route_block_display(self, driver):
        nav_page = RoutePage(driver)
        nav_page.set_route(Data.FIRST_ADDRESS, Data.SECOND_ADDRESS)
        nav_page = RoutePage(driver)
        route_block = nav_page.locate_route_block()
        assert route_block.get_attribute('class') == 'type-picker shown'

    @allure.title("Проверка ввода одинаковых адресов в поля отправления и назначения")
    def test_same_address_input(self, driver):
        nav_page = RoutePage(driver)
        nav_page.set_route(Data.FIRST_ADDRESS, Data.FIRST_ADDRESS)
        nav_page = RoutePage(driver)
        price_text = nav_page.get_route_price()
        duration_text = nav_page.get_route_duration()
        assert price_text == Data.ADDRESS_TEXT and duration_text == Data.ADDRESS_DURATION

    @allure.title("Проверка переключения с Быстрого на Оптимальный режим и пересчёта стоимости")
    def test_tab_switch(self, driver):
        nav_page = RoutePage(driver)
        nav_page.set_route(Data.FIRST_ADDRESS, Data.SECOND_ADDRESS)
        nav_page = RoutePage(driver)
        initial_price = nav_page.get_route_price()
        nav_page.select_optimal_mode()
        active_tab = nav_page.get_active_tab()
        updated_price = nav_page.get_route_price()
        assert active_tab == Data.NAME_TAB_OPTIMAL and initial_price != updated_price

    @allure.title("Проверка перехода на режим Свой")
    def test_custom_mode(self, driver):
        nav_page = RoutePage(driver)
        nav_page.set_route(Data.FIRST_ADDRESS, Data.SECOND_ADDRESS)
        nav_page = RoutePage(driver)
        nav_page.select_custom_mode()
        active_tab = nav_page.get_active_tab()
        disabled_types = nav_page.locate_disabled_types()
        assert active_tab == Data.NAME_TAB_CUSTOM and len(disabled_types) == 0

    @allure.title("Проверка отображения кнопки заказа такси")
    def test_order_taxi_button_visibility(self, driver):
        nav_page = RoutePage(driver)
        nav_page.set_route(Data.FIRST_ADDRESS, Data.SECOND_ADDRESS)
        nav_page = RoutePage(driver)
        nav_page.select_custom_mode()
        nav_page.select_fast_mode()
        assert nav_page.is_order_taxi_button_visible()

    @allure.title("Проверка отображения кнопки бронирования такси")
    def test_book_taxi_button_visibility(self, driver):
        nav_page = RoutePage(driver)
        nav_page.set_route(Data.FIRST_ADDRESS, Data.SECOND_ADDRESS)
        nav_page = RoutePage(driver)
        nav_page.select_custom_mode()
        nav_page.select_custom_drive_type()
        assert nav_page.is_book_taxi_button_visible()

    @allure.title("Проверка корректного отображения маршрута")
    def test_route_rendering(self, driver):
        nav_page = RoutePage(driver)
        nav_page.set_route(Data.FIRST_ADDRESS, Data.SECOND_ADDRESS)
        nav_page.input_from_field(Data.FIRST_ADDRESS)
        nav_page.input_to_field(Data.SECOND_ADDRESS)
        route_points = nav_page.locate_route_points()
        assert route_points[0].text == Data.CHECK_FIRST_ADDRESS and route_points[1].text == Data.SECOND_ADDRESS