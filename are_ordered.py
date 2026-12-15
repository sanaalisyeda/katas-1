def are_ordered(numbers):
    if len(numbers) == 0:
        return False
    for i in range(len(numbers) - 1):
        if numbers[i] > numbers[i+1]:
            return False
        
    return True
print(are_ordered([1,2,5,8]))
print(are_ordered([1,5,2,8]))
print(are_ordered([]))
