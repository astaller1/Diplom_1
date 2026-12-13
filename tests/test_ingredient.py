import allure
import pytest
from ingredient import Ingredient
from ingredient_types import INGREDIENT_TYPE_SAUCE, INGREDIENT_TYPE_FILLING


@allure.feature('Класс Ingredient')
class TestIngredient:
    @allure.title('Получение стоимости ингредиента')
    def test_get_price_returns_ingredient_price(self):
        ingredient = Ingredient(INGREDIENT_TYPE_FILLING, 'sausage', 300.5)
        assert ingredient.get_price() == 300.5

    @allure.title('Получение названия ингредиента')
    def test_get_name_returns_ingredient_name(self):
        ingredient = Ingredient(INGREDIENT_TYPE_SAUCE, 'hot sauce', 100)
        assert ingredient.get_name() == 'hot sauce'

    @allure.title('Получение типа ингредиента')
    @pytest.mark.parametrize('ingredient_type', [INGREDIENT_TYPE_SAUCE, INGREDIENT_TYPE_FILLING])
    def test_get_type_returns_ingredient_type(self, ingredient_type):
        ingredient = Ingredient(ingredient_type, 'dinosaur', 200)
        assert ingredient.get_type() == ingredient_type
 