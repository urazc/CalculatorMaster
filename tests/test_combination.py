from operations.combination import combination  


def test_initial():
    assert True


def test_combination_of_five_choose_two():
    # There are 10 ways to choose 2 items from 5.
    assert combination(5, 2) == 10
