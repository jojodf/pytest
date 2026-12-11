import pytest

from warehouse import Warehouse


@pytest.fixture
def empty_warehouse():
    """Geeft elke test een vers, leeg magazijn."""
    return Warehouse("Testmagazijn")


@pytest.fixture
def filled_warehouse():
    """Geeft elke test een magazijn met voorraad erin."""
    warehouse = Warehouse("Testmagazijn")
    warehouse.add("muis", 5)
    warehouse.add("laptop", 2)
    return warehouse


# VOORBEELD - Zo gebruik je een fixture: zet de naam tussen de haakjes
def test_voorbeeld_nieuw_magazijn_is_leeg(empty_warehouse):
    assert empty_warehouse.total_items() == 0
    assert empty_warehouse.product_count() == 0


def test_add_legt_product_in_magazijn(empty_warehouse):
    empty_warehouse.add("toetsenbord")
    assert empty_warehouse.stock_of("toetsenbord") == 1


def test_add_met_aantal_telt_op(empty_warehouse):
    empty_warehouse.add("kabel", 3)
    assert empty_warehouse.total_items() == 3


def test_add_twee_keer_zelfde_product_telt_bij_elkaar(empty_warehouse):
    empty_warehouse.add("kabel", 2)
    empty_warehouse.add("kabel", 3)
    assert empty_warehouse.stock_of("kabel") == 5


def test_filled_warehouse_heeft_twee_producten(filled_warehouse):
    assert filled_warehouse.product_count() == 2


def test_remove_haalt_product_eruit(filled_warehouse):
    filled_warehouse.remove("muis", 2)
    assert filled_warehouse.stock_of("muis") == 3


def test_remove_geeft_false_bij_te_weinig_voorraad(filled_warehouse):
    result = filled_warehouse.remove("laptop", 10)
    assert result is False


def test_remove_laat_voorraad_ongemoeid_als_het_niet_lukt(filled_warehouse):
    filled_warehouse.remove("laptop", 10)
    assert filled_warehouse.stock_of("laptop") == 2


def test_product_verdwijnt_als_voorraad_op_is(filled_warehouse):
    filled_warehouse.remove("laptop", 2)
    assert filled_warehouse.product_count() == 1


def test_has_stock_geeft_false_bij_onbekend_product(empty_warehouse):
    assert empty_warehouse.has_stock("bestaat-niet") is False


def test_clear_maakt_magazijn_leeg(filled_warehouse):
    filled_warehouse.clear()
    assert filled_warehouse.total_items() == 0


def test_elke_test_krijgt_een_vers_magazijn(empty_warehouse):
    assert empty_warehouse.total_items() == 0
