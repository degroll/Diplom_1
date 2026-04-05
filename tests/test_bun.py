import pytest
from data import BunData
from praktikum.bun import Bun


class TestBun:

    @pytest.mark.parametrize('bun_fixture, expected_res', BunData.NAME_CASES, indirect=['bun_fixture'])
    def test_get_name(self, bun_fixture, expected_res):
        assert bun_fixture.get_name() == expected_res

    @pytest.mark.parametrize('bun_fixture, expected_res', BunData.PRICE_CASES, indirect=['bun_fixture'])
    def test_get_price(self, bun_fixture, expected_res):
        assert bun_fixture.get_price() == expected_res

    @pytest.mark.parametrize('name, price', BunData.WRONG_CASES)
    def test_init_bun_with_wrong_params(self, name, price):
        bun = Bun(name, price)
        assert bun.name == name
        assert bun.price == price

  