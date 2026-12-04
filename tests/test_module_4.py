from app.modules.module_4.base import ContractSale


def assert_raises(exc_type, func, *args, **kwargs):
    try:
        func(*args, **kwargs)
    except exc_type:
        return
    raise AssertionError(f"Beklenen {exc_type.__name__} hatasi olusmadi.")


def test_contract_sale_valid_calculation():
    sale = ContractSale("S1", "H1", "Ali", 10.0, 50.0, "2026-12-03")
    assert sale.is_valid_contract() is True
    assert sale.can_modify() is True
    assert sale.calculate_total() == 425.0
    assert sale.discount_amount() == 75.0


def test_contract_sale_discount_update():
    sale = ContractSale("S2", "H2", "Ayse", 20.0, 40.0, "2026-12-03")
    sale.set_discount_rate(0.25)
    assert sale.discount_amount() == 200.0
    assert sale.calculate_total() == 600.0


def test_contract_sale_invalid_discount_raises():
    sale = ContractSale("S3", "H3", "Mehmet", 10.0, 30.0, "2026-12-03")
    assert_raises(ValueError, sale.set_discount_rate, 1.5)
    assert_raises(ValueError, sale.set_discount_rate, -0.1)


def test_buyer_and_date_validation():
    valid_sale = ContractSale("S4", "H4", "Zeynep", 5.0, 20.0, "2026-12-03")
    valid_sale.validate_buyer_name()
    valid_sale.validate_sale_date()

    assert_raises(
        ValueError,
        ContractSale,
        "S5",
        "H5",
        "   ",
        5.0,
        20.0,
        "2026-12-03",
    )

    empty_date = ContractSale("S6", "H6", "Can", 5.0, 20.0, "")
    assert_raises(ValueError, empty_date.validate_sale_date)


def run_all_tests():
    test_contract_sale_valid_calculation()
    test_contract_sale_discount_update()
    test_contract_sale_invalid_discount_raises()
    test_buyer_and_date_validation()
    print("Tum testler basarili!")


if __name__ == "__main__":
    run_all_tests()