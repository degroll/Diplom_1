import pytest
from praktikum.burger import Burger
from data import BurgerData


class TestBurger:
    def test_init_burger_without_bun_ingredient(self):
        burger = Burger()
        assert burger.bun is None
        assert burger.ingredients == []

    def test_set_buns(self, burger, mock_bun):
        burger.set_buns(mock_bun)
        assert burger.bun == mock_bun

    def test_add_ingredient(self, burger, mock_ingredient):
        burger.add_ingredient(mock_ingredient)
        assert len(burger.ingredients) == 1
        assert burger.ingredients[0] == mock_ingredient

    def test_add_some_ingredient(self, burger, mock_ingredient, mock_filling):
        burger.add_ingredient(mock_ingredient)
        burger.add_ingredient(mock_filling)
        assert len(burger.ingredients) == 2
        assert burger.ingredients[0] == mock_ingredient
        assert burger.ingredients[1] == mock_filling

    def test_remove_ingredient(self, burger, mock_ingredient, mock_filling):
        burger.add_ingredient(mock_ingredient)
        burger.add_ingredient(mock_filling)
        burger.remove_ingredient(0)
        assert len(burger.ingredients) == 1
        assert burger.ingredients[0] == mock_filling

    def test_move_ingredient_forward(self, burger, mock_filling, mock_ingredient, mock_sauce):
        burger.add_ingredient(mock_ingredient)
        burger.add_ingredient(mock_filling)
        burger.add_ingredient(mock_sauce)
        burger.move_ingredient(2, 1)
        assert burger.ingredients[0] == mock_ingredient
        assert burger.ingredients[1] == mock_sauce
        assert burger.ingredients[2] == mock_filling

    def test_get_price(self, burger_with_ingredients):
        data = burger_with_ingredients
        burger = data["burger"]
        price = burger.get_price()
        expected_price = data['bun'].get_price.return_value * 2 + data['filling'].get_price.return_value + data['sauce'].get_price.return_value
        assert price == expected_price

    def test_get_receipt_with_ingredients(self, burger_with_ingredients):
        data = burger_with_ingredients
        burger = data["burger"]
        receipt = burger.get_receipt()
        receipt_lines = receipt.split('\n')
        assert receipt_lines[0] == BurgerData.EXPECTED_BUN
        assert receipt_lines[1] == BurgerData.EXPECTED_FILLING
        assert receipt_lines[2] == BurgerData.EXPECTED_SAUCE
        assert receipt_lines[3] == BurgerData.EXPECTED_BUN
        assert receipt_lines[4] == ''
        assert receipt_lines[5] == f'Price: {BurgerData.EXPECTED_PRICE}'

    def test_get_receipt_without_ingredients(self, burger, mock_bun):
        burger.set_buns(mock_bun)
        receipt = burger.get_receipt()
        receipt_lines = receipt.split('\n')
        expected_bun = BurgerData.EXPECTED_BUN
        expected_price = mock_bun.get_price.return_value * 2
        assert len(receipt_lines) == 4
        assert receipt_lines[0] and receipt_lines[1] == expected_bun
        assert receipt_lines[2] == '' and receipt_lines[3] == f'Price: {expected_price}'



