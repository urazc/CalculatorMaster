from operations.permutation import permutation


def test_initial():
    assert True


def test_permutation_of_five_choose_two():
    # There are 5 * 4 ordered ways to select 2 items from 5.
    assert permutation(5, 2) == 20
