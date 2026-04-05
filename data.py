from praktikum.ingredient_types import INGREDIENT_TYPE_SAUCE, INGREDIENT_TYPE_FILLING

class BunData:
    NAME_CASES = [
        (('crathorn bun', 1255), 'crathorn bun'),
        (('fluorescent bun', 988), 'fluorescent bun'),
        (('', 999), '')
        ]

    PRICE_CASES = [
        (('crathorn bun', 1255), 1255),
        (('fluorescent bun', 988), 988),
        (('', 999), 999),
        (('kivi bun', 0), 0)
        ]

    WRONG_CASES = [
        (None, 118),
        ("bun", "200"),
        (123, "1")
    ]


class IngredientData:
    NAME_CASES = [
        ((INGREDIENT_TYPE_SAUCE, 'Spicy-X', 90), 'Spicy-X'),
        ((INGREDIENT_TYPE_SAUCE, 'Space Sauce', 80), 'Space Sauce'),
        ((INGREDIENT_TYPE_FILLING, 'Protostomia', 1337), 'Protostomia'),
        (('', '', 123), '')
        ]

    PRICE_CASES = [
        ((INGREDIENT_TYPE_SAUCE, 'Spicy-X', 90), 90),
        ((INGREDIENT_TYPE_SAUCE, 'Space Sauce', 80), 80),
        ((INGREDIENT_TYPE_FILLING, 'Protostomia', 1337), 1337),
        (('', '', 123), 123)
        ]
    
    INGREDIENT_CASES = [
        ((INGREDIENT_TYPE_SAUCE, 'Spicy-X', 90), INGREDIENT_TYPE_SAUCE),
        ((INGREDIENT_TYPE_SAUCE, 'Space Sauce', 80), INGREDIENT_TYPE_SAUCE),
        ((INGREDIENT_TYPE_FILLING, 'Protostomia', 1337), INGREDIENT_TYPE_FILLING),
        (('', '', 123), '')
        ]

    WRONG_CASES = [
        (118, None, 118),
        ("kreivi", "bun", "200"),
        (True, 123, "1"),
        (None, False, True),
        ('', '', '')
    ]

class BurgerData:
    EXPECTED_BUN = '(==== test bun ====)'
    EXPECTED_FILLING = '= filling test ingr2 ='
    EXPECTED_SAUCE = f'= sauce test ingr3 ='
    EXPECTED_PRICE = 370

class DatabaseData:
    DATABASE_BUNS = [
        (0, 'black bun', 100),
        (1, 'white bun', 200),
        (2, 'red bun', 300)
    ]
    DATABASE_INGREDIENTS = [
        (0, INGREDIENT_TYPE_SAUCE, "hot sauce", 100),
        (1, INGREDIENT_TYPE_SAUCE, "sour cream", 200),
        (2, INGREDIENT_TYPE_SAUCE, "chili sauce", 300),
        (3, INGREDIENT_TYPE_FILLING, "cutlet", 100),
        (4, INGREDIENT_TYPE_FILLING, "dinosaur", 200),
        (5, INGREDIENT_TYPE_FILLING, "sausage", 300)
    ]