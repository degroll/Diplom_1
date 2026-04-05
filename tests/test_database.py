import pytest
from data import DatabaseData

class TestDatabase:
    @pytest.mark.parametrize('index, expected_name, expected_price', DatabaseData.DATABASE_BUNS)
    def test_buns(self, database, index, expected_name, expected_price):
        bun = database.available_buns()[index]
        assert bun.get_name() == expected_name
        assert bun.get_price() == expected_price
    
    @pytest.mark.parametrize('index, expected_type, expected_name, expected_price', DatabaseData.DATABASE_INGREDIENTS)
    def test_ingredients(self, database, index, expected_type, expected_name, expected_price):
        ingredient = database.available_ingredients()[index]
        assert ingredient.get_type() == expected_type
        assert ingredient.get_name() == expected_name
        assert ingredient.get_price() == expected_price

    def test_count(self, database):
        assert len(database.available_buns()) == 3
        assert len(database.available_ingredients()) == 6
