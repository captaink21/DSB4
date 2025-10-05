import pytest
from financial import get_financial_data_from_file


def test_total_revenue_returns_data():
    result = get_financial_data_from_file("Total Revenue")
    assert "Total Revenue" in result[0]
    assert len(result) > 1 


def test_return_type_is_tuple():
    result = get_financial_data_from_file("Total Revenue")
    assert isinstance(result, tuple)


def test_invalid_field_raises_exception():
    with pytest.raises(Exception):
        get_financial_data_from_file("NonExistentField")



