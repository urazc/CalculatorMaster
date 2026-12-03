import pytest
from operations.circle_area import circle_area

def test_circle_area():
        #Checks that circle_area  can correctly workout a circle
        #area given a integer.
    assert circle_area(7) == pytest.approx(153.93804002589985)

def test_decimal_circle_area():
        #Checks that the circle area function can perform with decimal numbers
        #Both need pytest.approx due to using pie therefore it will always 
        #be a decimal.
        assert circle_area(10.5) == pytest.approx(346.3605900582747)


