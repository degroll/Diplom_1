import pytest
from data import IngredientData
from praktikum.ingredient import Ingredient


class TestIngredient:

    @pytest.mark.parametrize('ingredient_fixture, expected_res', IngredientData.NAME_CASES, indirect=['ingredient_fixture'])
    def test_get_name(self, ingredient_fixture, expected_res):
        assert ingredient_fixture.get_name() == expected_res

    @pytest.mark.parametrize('ingredient_fixture, expected_res', IngredientData.PRICE_CASES, indirect=['ingredient_fixture'])
    def test_get_price(self, ingredient_fixture, expected_res):
        assert ingredient_fixture.get_price() == expected_res

    @pytest.mark.parametrize('ingredient_fixture, expected_res', IngredientData.INGREDIENT_CASES, indirect=['ingredient_fixture'])
    def test_get_price(self, ingredient_fixture, expected_res):
        assert ingredient_fixture.get_type() == expected_res    

    @pytest.mark.parametrize('ingredient_type, name, price', IngredientData.WRONG_CASES)
    def test_init_bun_with_wrong_params(self, ingredient_type, name, price):
        ingredient = Ingredient(ingredient_type, name, price)
        assert ingredient.type == ingredient_type
        assert ingredient.name == name
        assert ingredient.price == price
