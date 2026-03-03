import sys
import os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import pytest
from praktikum.bun import Bun
from praktikum.ingredient import Ingredient
from unittest.mock import Mock
from praktikum.burger import Burger
from praktikum.database import Database


@pytest.fixture
def bun_fixture(request):
    name, price = request.param
    return Bun(name, price)


@pytest.fixture
def ingredient_fixture(request):
    ingredient_type, name, price = request.param
    return Ingredient(ingredient_type, name, price)

@pytest.fixture
def burger():
    return Burger()

@pytest.fixture
def mock_bun():
    bun = Mock()
    bun.get_name.return_value = 'test bun'
    bun.get_price.return_value = 100
    return bun

@pytest.fixture
def mock_ingredient():
    ingredient = Mock()
    ingredient.get_type.return_value = 'filling'
    ingredient.get_name.return_value = 'test ingr'
    ingredient.get_price.return_value = 50
    return ingredient

@pytest.fixture
def burger_with_bun(burger, mock_bun):
    burger.set_buns(mock_bun)
    return burger

@pytest.fixture
def burger_with_ingredients(burger, mock_bun, mock_filling, mock_sauce):
    burger.set_buns(mock_bun)
    burger.add_ingredient(mock_filling)
    burger.add_ingredient(mock_sauce)
    return {
        'burger': burger,
        'bun': mock_bun,
        'filling': mock_filling,
        'sauce': mock_sauce
    }

@pytest.fixture
def mock_filling():
    filling = Mock()
    filling.get_type.return_value = 'FILLING'
    filling.get_name.return_value = 'test ingr2'
    filling.get_price.return_value = 90
    return filling

@pytest.fixture
def mock_sauce():
    sauce = Mock()
    sauce.get_type.return_value = 'SAUCE'
    sauce.get_name.return_value = 'test ingr3'
    sauce.get_price.return_value = 80
    return sauce

@pytest.fixture
def database():
    return Database()





