def are_ordered(numbers):
    if not numbers:
        return False
    for i in range(len(numbers) - 1):
        if numbers[i] < numbers[i+1]:
          return True
        else:
            return False










def test_returns_false_if_not_numbers():
    assert are_ordered([]) == False
def test_returns_true_if_numbers_in_ascending_order():
    assert are_ordered([3,4,5,6,7]) == True
def test_returns_false_if_numbers_not_in_ascending_order():
    assert are_ordered([7,6,5,4,3]) == False