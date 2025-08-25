import pytest
import allure
from pages.tariff_page import TariffPage
from pages.route_page import RoutePage
from data import Data


@allure.title("Тарифы")
class TestTariffPage:
    @allure.title("Проверка отображения списка тарифов")
    def test_pricing_options(self, driver):
        nav_page = RoutePage(driver)
        nav_page.set_route(Data.FIRST_ADDRESS, Data.SECOND_ADDRESS)
        nav_page = RoutePage(driver)
        nav_page.request_taxi()
        pricing_page = TariffPage(driver)
        current_tariff = pricing_page.get_current_tariff()
        tariff_names = pricing_page.fetch_tariff_names()
        assert tariff_names == Data.TARIFFS_NAME and current_tariff.get_attribute('class') == 'tcard active'

    @allure.title("Проверка видимости секции с опциями тарифов")
    def test_tariff_options_visibility(self, driver):
        nav_page = RoutePage(driver)
        nav_page.set_route(Data.FIRST_ADDRESS, Data.SECOND_ADDRESS)
        nav_page = RoutePage(driver)
        nav_page.request_taxi()
        pricing_page = TariffPage(driver)
        options_visible = pricing_page.verify_tariff_options_block()
        assert options_visible

    @allure.title("Проверка содержимого всплывающего окна с информацией о тарифе")
    @pytest.mark.xfail(reason="Баг с перепутанным описанием тарифов Сонный и Разговорчивый")
    @pytest.mark.parametrize(
        "tariff_name, tariff_description",
        [
            ('Рабочий', 'Для деловых особ, которых отвлекают'),
            ('Сонный', 'Для тех, кто не выспался'),
            ('Отпускной', 'Если пришла пора отдохнуть'),
            ('Разговорчивый', 'Если мысли не выходят из головы'),
            ('Утешительный', 'Если хочется свернуться калачиком'),
            ('Глянцевый', 'Если нужно блистать')
        ]
    )
    def test_tariff_info(self, driver, tariff_name, tariff_description):
        nav_page = RoutePage(driver)
        nav_page.set_route(Data.FIRST_ADDRESS, Data.SECOND_ADDRESS)
        nav_page = RoutePage(driver)
        nav_page.request_taxi()
        pricing_page = TariffPage(driver)
        pricing_page.select_tariff(tariff_name)
        pricing_page.hover_tariff_info_icon()
        active_tariff, tariff_info, tariff_desc = pricing_page.fetch_active_tariff_info()
        assert active_tariff == tariff_name and tariff_info == tariff_name and tariff_desc == tariff_description