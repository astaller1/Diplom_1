import allure
import pytest
from bun import Bun

@allure.feature('Класс Bun')
class TestBun:
    @allure.title('Получение названия булочки')
    @pytest.mark.parametrize('name', ["black bun", "white bun"])
    def test_get_name_returns_bun_name(self, name):
        bun = Bun(name, 100)
        assert bun.get_name() == name

    @allure.title('Получение цены булочки')
    @pytest.mark.parametrize('price', [100, 200.5])
    def test_get_price_returns_bun_price(self, price):
        bun = Bun('black bun', price)
        assert bun.get_price() == price
 