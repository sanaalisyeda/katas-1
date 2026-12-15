def sum_args(*numbers):
    try:  
        return sum(numbers)
    except: 
        return 0

print(sum_args(1,2,3))
print(sum_args())

def sum_argument(*numbers):
    sum = 0
    for i in numbers:
        sum += i
    return sum
print(sum_argument(1,2,3))
print(sum_argument())
        