import allure
from database import Database
from ingredient_types import INGREDIENT_TYPE_SAUCE, INGREDIENT_TYPE_FILLING


@allure.feature('Класс Database')
class TestDatabase:
    @allure.title('Проверка списка доступных булочек в базе данных')
    def test_available_buns_returns_default_buns(self):
        database = Database()
        buns = database.available_buns()
        assert len(buns) == 3
        assert [(bun.get_name(), bun.get_price()) for bun in buns] == [
            ("black bun", 100),
            ("white bun", 200),
            ("red bun", 300)
        ]

    @allure.title('Проверка списка доступных ингредиентов в базе данных')
    def test_available_ingredients_returns_default_ingredients(self):
        database = Database()
        ingredients = database.available_ingredients()
        assert len(ingredients) == 6
        assert [(ing.get_type(), ing.get_name(), ing.get_price()) for ing in ingredients] == [
            (INGREDIENT_TYPE_SAUCE, "hot sauce", 100),
            (INGREDIENT_TYPE_SAUCE, "sour cream", 200),
            (INGREDIENT_TYPE_SAUCE, "chili sauce", 300),
            (INGREDIENT_TYPE_FILLING, "cutlet", 100),
            (INGREDIENT_TYPE_FILLING, "dinosaur", 200),
            (INGREDIENT_TYPE_FILLING, "sausage", 300)
        ]
 