import pytest
from operations.log_base_10 import log_base_10


def test_initial():
    assert True


def test_log_base_10_of_one_thousand():
    # 10 to the power of 3 is 1,000.
    assert log_base_10(1000) == pytest.approx(3)
