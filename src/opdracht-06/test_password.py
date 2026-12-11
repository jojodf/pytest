import pytest

from password import (
    has_digit,
    has_uppercase,
    has_special,
    is_long_enough,
    password_score,
    password_strength,
    find_problems,
)


# VOORBEELD - Zo deed je het tot nu toe: 1 test per geval
def test_voorbeeld_has_digit_vindt_cijfer():
    assert has_digit("abc1") is True


def test_voorbeeld_has_digit_zonder_cijfer():
    assert has_digit("abc") is False


# VOORBEELD - Zelfde twee tests, maar nu met parametrize
@pytest.mark.parametrize(
    "password, expected",
    [
        ("abc1", True),
        ("abc", False),
        ("", False),
        ("1234", True),
        ("wachtwoord9", True),
    ],
)
def test_voorbeeld_has_digit_met_parametrize(password, expected):
    assert has_digit(password) is expected


@pytest.mark.parametrize(
    "password, expected",
    [
        ("Abc", True),
        ("abc", False),
        ("", False),
        ("123ABC", True),
    ],
)
def test_has_uppercase(password, expected):
    assert has_uppercase(password) is expected


@pytest.mark.parametrize(
    "password, expected",
    [
        ("abc!", True),
        ("abc", False),
        ("", False),
        ("pass?word", True),
    ],
)
def test_has_special(password, expected):
    assert has_special(password) is expected


@pytest.mark.parametrize(
    "password, expected",
    [
        ("", False),
        ("1234567", False),
        ("12345678", True),
        ("123456789", True),
    ],
)
def test_is_long_enough(password, expected):
    assert is_long_enough(password) is expected


@pytest.mark.parametrize(
    "password, expected_score",
    [
        ("abc", 0),
        ("abcdefgh", 1),
        ("abcdefg1", 2),
        ("Abcdefg1", 3),
        ("Abcdef1!", 4),
    ],
)
def test_password_score(password, expected_score):
    assert password_score(password) == expected_score


@pytest.mark.parametrize(
    "password, expected_strength",
    [
        ("abc", "zwak"),
        ("abcdefgh", "zwak"),
        ("abcdefg1", "gemiddeld"),
        ("Abcdefg1", "gemiddeld"),
        ("Abcdef1!", "sterk"),
        ("ABCDEFG1!", "sterk"),
    ],
)
def test_password_strength(password, expected_strength):
    assert password_strength(password) == expected_strength


def test_find_problems_bij_slecht_wachtwoord():
    result = find_problems("abc")
    assert result == ["te kort", "geen cijfer", "geen hoofdletter", "geen leesteken"]


def test_find_problems_bij_perfect_wachtwoord():
    result = find_problems("Abcdef1!")
    assert result == []


@pytest.mark.parametrize(
    "password, problem",
    [
        ("abcdefgh", "geen cijfer"),
        ("abcdefgh1", "geen hoofdletter"),
        ("Abcdefg1", "geen leesteken"),
        ("Abc1!", "te kort"),
    ],
)
def test_find_problems_bevat_probleem(password, problem):
    assert problem in find_problems(password)
