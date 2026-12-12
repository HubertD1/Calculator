from batch_calculator import process_calculation

import pytest

def test_add():
	assert process_calculation("add", "4", "6") == ("OK", 10, "")

def test_subtract():
	assert process_calculation("subtract", "12", "7") == ("OK", 5, "")

def test_multiply():
	assert process_calculation("multiply", "4", "3") == ("OK", 12, "")

def test_divide():
	assert process_calculation("divide", "12", "4") == ("OK", 3, "")

def test_divide_by_zero():
	assert process_calculation("divide", "5", "0") == ("ERROR", "", "DIVISION_BY_ZERO")

def test_negative_numbers():
	assert process_calculation("divide", "-4", "2") == ("OK", -2, "")
	assert process_calculation("add", "-4", "3") == ("OK", -1, "")
	assert process_calculation("multiply", "-4", "2") == ("OK", -8, "")
	assert process_calculation("subtract", "-4", "2") == ("OK", -6, "")

def test_decimal_numbers():
	#passes
	assert process_calculation("divide", "4.2", "2") == ("OK", pytest.approx(2.1), "")
	assert process_calculation("add", "2.34", "3.53") == ("OK", pytest.approx(5.87), "")
	assert process_calculation("multiply", "4.3", "2") == ("OK", pytest.approx(8.6), "")
	assert process_calculation("subtract", "6.2", "2.4") == ("OK", pytest.approx(3.8), "")
	#errors
	assert process_calculation("divide", "4.243", "2.4324") == ("ERROR", "", "INVALID_NUMBER")
	assert process_calculation("add", "2.3424", "3.53") == ("ERROR", "", "INVALID_NUMBER")
	assert process_calculation("multiply", "4.3432", "2") == ("ERROR", "", "INVALID_NUMBER")
	assert process_calculation("subtract", "6.2", "2.4535") == ("ERROR", "", "INVALID_NUMBER")

def test_too_large_numbers():
	assert process_calculation("add", "1000", "-1000") == ("OK", 0, "")
	assert process_calculation("add", "1001", "-1000") == ("ERROR", "", "INVALID_NUMBER")
	assert process_calculation("multiply", "1000", "-1001") == ("ERROR", "", "INVALID_NUMBER")
	assert process_calculation("divide", "10", "-99999") == ("ERROR", "", "INVALID_NUMBER")

def test_unknown_operators():
	assert process_calculation("adds", "1000", "-1000") == ("ERROR", "", "UNKNOWN_OPERATION")
	assert process_calculation("sub", "6.2", "2.4") == ("ERROR", "", "UNKNOWN_OPERATION")

def test_whitespace():
	assert process_calculation("divide ", "12", "4") == ("OK", 3, "")
	assert process_calculation(" multiply    ", "4", "3") == ("OK", 12, "")
	assert process_calculation("        subtract", "12", "7") == ("OK", 5, "")
	assert process_calculation("add            ", "4", "6") == ("OK", 10, "")