import allure
import pytest
from unittest.mock import Mock
from burger import Burger
from bun import Bun
from ingredient import Ingredient
from ingredient_types import INGREDIENT_TYPE_SAUCE, INGREDIENT_TYPE_FILLING


@allure.feature('Класс бургер')
class TestBurger:
    @allure.title('Проверка начальных значений бургера')
    def test_init_burger_default_clear(self):
        burger = Burger()
        assert burger.bun is None
        assert burger.ingredients == []

    @allure.title('Добавления булочки в бургер')
    def test_set_buns_sets_buns_correctly(self):
        burger = Burger()
        mock_bun = Mock(spec=Bun)

        burger.set_buns(mock_bun)
        assert burger.bun == mock_bun

    @allure.title('Добавление ингредентов в бургер')
    def test_add_ingredient_appends_to_list(self):
        burger = Burger()
        mock_ingredient = Mock(spec=Ingredient)

        burger.add_ingredient(mock_ingredient)
        assert burger.ingredients == [mock_ingredient]

    @allure.title('Удаление ингредиента')
    def test_remove_ingredient_removes_ing_by_index(self):
        burger = Burger()
        mock_ing_1 = Mock(spec=Ingredient)
        mock_ing_2 = Mock(spec=Ingredient)

        burger.add_ingredient(mock_ing_1)
        burger.add_ingredient(mock_ing_2)

        burger.remove_ingredient(0)

        assert burger.ingredients == [mock_ing_2]

    @allure.title('Изменения позиции ингредиента')
    def test_move_ingredient_moves_position(self):
        burger = Burger()
        mock_ing_1 = Mock(spec=Ingredient)
        mock_ing_2 = Mock(spec=Ingredient)
        mock_ing_3 = Mock(spec=Ingredient)

        burger.add_ingredient(mock_ing_1)
        burger.add_ingredient(mock_ing_2)
        burger.add_ingredient(mock_ing_3)

        burger.move_ingredient(0,2)
        assert burger.ingredients == [mock_ing_2, mock_ing_3, mock_ing_1]

    @allure.title('Расчет стоимости бургера с разными ингредиентами')
    @pytest.mark.parametrize('bun_price, ingredient_prices, total_price', 
                             [
                                 (100, [], 200),
                                 (100, [20], 220),
                                 (120.5, [30.5, 50], 321.5)
                             ]
                        ) 
    def test_get_price_returns_burger_price_correctly(self, bun_price, ingredient_prices, total_price):
        burger = Burger()
        mock_bun = Mock(spec=Bun)
        mock_bun.get_price.return_value = bun_price
        burger.set_buns(mock_bun)

        for price in ingredient_prices:
            mock_ing = Mock(spec=Ingredient)
            mock_ing.get_price.return_value = price
            burger.add_ingredient(mock_ing)

        assert burger.get_price() == total_price


    @allure.title('Формирование текста чека бургера')
    def test_get_receipt_returns_correct_string(self):
        burger = Burger()

        mock_bun = Mock(spec=Bun)
        mock_bun.get_name.return_value = 'red bun'
        mock_bun.get_price.return_value = 150
        burger.set_buns(mock_bun)

        mock_sauce = Mock(spec=Ingredient)
        mock_sauce.get_type.return_value = INGREDIENT_TYPE_SAUCE
        mock_sauce.get_name.return_value = 'chili sauce'
        mock_sauce.get_price.return_value = 50
        burger.add_ingredient(mock_sauce)
        
        mock_filling = Mock(spec=Ingredient)
        mock_filling.get_type.return_value = INGREDIENT_TYPE_FILLING
        mock_filling.get_name.return_value = 'cutlet'
        mock_filling.get_price.return_value = 100
        burger.add_ingredient(mock_filling)

        expected_receipt = (
            '(==== red bun ====)\n'
            '= sauce chili sauce =\n'
            '= filling cutlet =\n'
            '(==== red bun ====)\n'
            '\n'
            'Price: 450'
        )

        assert burger.get_receipt() == expected_receipt
 