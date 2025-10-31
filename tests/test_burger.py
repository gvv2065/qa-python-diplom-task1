import pytest
from unittest.mock import Mock
from praktikum.burger import Burger
from praktikum.bun import Bun
from praktikum.ingredient import Ingredient


class TestBurger:

    def test_init(self):
        burger = Burger()
        assert burger.bun is None
        assert burger.ingredients == []

    def test_set_buns(self, sample_bun):
        burger = Burger()
        bun = Bun("булочка с кунжутом", 100.0)
        burger.set_buns(bun)
        assert burger.bun == bun

    def test_add_ingredient(self):
        burger = Burger()
        ingredient = Ingredient("сыр", "начинка", 50.0)
        burger.add_ingredient(ingredient)
        assert len(burger.ingredients) == 1
        assert burger.ingredients[0] == ingredient

    def test_remove_ingredient(self):
        burger = Burger()
        burger.add_ingredient(Ingredient("сыр", "начинка", 50.0))
        burger.remove_ingredient(0)
        assert len(burger.ingredients) == 0

    def test_remove_ingredient_index_error(self):
        burger = Burger()
        with pytest.raises(IndexError):
            burger.remove_ingredient(0)

    def test_move_ingredient(self):
        burger = Burger()
        ing1 = Ingredient("сыр", "начинка", 50.0)
        ing2 = Ingredient("говяжья котлета", "начинка", 50.0)
        burger.add_ingredient(ing1)
        burger.add_ingredient(ing2)
        burger.move_ingredient(0, 1)
        assert burger.ingredients[0] == ing2
        assert burger.ingredients[1] == ing1

    def test_move_ingredient_index_error(self):
        with pytest.raises(IndexError):
            Burger().move_ingredient(1, 0)

    @pytest.mark.parametrize(
        "bun_price, ingredient_prices, expected_price",
        [
            (100.0, [], 200.0),
            (100.0, [50.0], 250.0),
            (80.0, [30.0, 40.0], 230),
        ]
    )
    def test_get_price(
        self, bun_price, ingredient_prices, expected_price
    ):
        burger = Burger()
        burger.set_buns(Bun("булочка с кунжутом", bun_price))

        for index, price in enumerate(ingredient_prices):
            ing = Ingredient(f"Начинка ${index}", "начинка", price)
            burger.add_ingredient(ing)

        assert burger.get_price() == expected_price

    @pytest.mark.parametrize(
        "bun_name, ingredients_data, expected_print",
        [
            (
                "Булочка с кунжутом",
                [],
                '(==== Булочка с кунжутом ====)\n(==== Булочка с кунжутом ====)\n\nPrice: 200.0'
            ),
            (
                "Булочка",
                [("Сыр", "начинка", 50.0)],
                '(==== Булочка ====)\n= начинка Сыр =\n(==== Булочка ====)\n\nPrice: 250.0'
            ),
            (
                "Булочка",
                [
                    ("ветчина", "начинка", 150.0),
                    ("кисло-сладкий", "соус", 20.0),
                ],
               '(==== Булочка ====)\n= начинка ветчина =\n= соус кисло-сладкий =\n(==== Булочка ====)\n\nPrice: 370.0'
            ),
        ],
    )
    def test_get_receipt(
        self,
        bun_name,
        ingredients_data,
        expected_print,
    ):
        mock_bun = Mock()
        mock_bun.get_name.return_value = bun_name
        mock_bun.get_price.return_value = 100.0

        burger = Burger()
        burger.set_buns(mock_bun)

        for name, type_, price in ingredients_data:
            ing = Mock()
            ing.get_name.return_value = name
            ing.get_type.return_value = type_
            ing.get_price.return_value = price
            burger.add_ingredient(ing)

        assert burger.get_receipt() == expected_print