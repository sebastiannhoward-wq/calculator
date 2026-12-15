import pytest
from calculator import add, subtract, multiply, divide, CircleArea, errorFunc
from batch_calculator import process_calculation

def test_add():
	assert add(2, 3) == 5

def test_divide():
	assert divide(6, 2) == 3

def test_subtract():
	assert subtract(7,3) == 4

def test_multiply():
	assert multiply(5,3) == 15

def test_negative_addition():
	#arrange
	a= 7
	b= -2

	#act
	result = add(a,b)

	#assert
	assert result == 5

def test_circleArea():
	assert CircleArea(-4) == "Error"

def test_missing_requirement():
	assert errorFunc(5, "", 3) == None

def test_batch_calculator():
	#testing addition
	assert process_calculation("add", "5", "1") == ("OK", 6, "")
	assert process_calculation("add", "3.2", "-2") == pytest.approx(("OK", 1.2, ""))
	assert process_calculation("add", "whoops", "5") == ("ERROR", "", "INVALID_NUMBER")

	#testing subtration
	assert process_calculation("subtract", "8", "4") == ("OK", 4, "")
	assert process_calculation("subtract", "-9", "5.5") == pytest.approx(("OK", -14.5, ""))
	assert process_calculation("subtract", "16", "poop") == ("ERROR", "", "INVALID_NUMBER")

	#testing multiplication
	assert process_calculation("multiply", "7", "3") == ("OK", 21, "")
	assert process_calculation("multiply", "-1", "9.6") == pytest.approx(("OK", -9.6, ""))
	assert process_calculation("multiply", "add", "yow") == ("ERROR", "", "INVALID_NUMBER")

	#testing division
	assert process_calculation("divide", "32", "4") == ("OK", 8, "")
	assert process_calculation("divide", "13", 2) == pytest.approx(("OK", 6.5, ""))
	assert process_calculation("divide", "wrong", "8") == ("ERROR", "", "INVALID_NUMBER")
	assert process_calculation("divide", "0", "5") == ("ERROR", "", "DIVISION_BY_ZERO")


