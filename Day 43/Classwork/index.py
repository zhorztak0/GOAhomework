def find_average(nums):
    total = 0
    
    for i in nums:
        total += i
        
    return total / len(nums)

print(find_average([1,3,5,7]))



def basic_op(operator, value1, value2):
    if operator == '+':
        return value1 + value2
    elif operator =='-':
        return value1 - value2
    elif operator == '*':
        return value1 * value2
    elif operator == '/':
        return value1 / value2

print(basic_op('+', 4, 7))
print(basic_op('-', 15, 18))
print(basic_op('*', 5, 5))
print(basic_op('/', 49, 7))



def is_triangle(a, b, c):
    if a + b > c and a + c > b and b + c > a:
        return True
    else:
        return False


print(is_triangle(1,4,3))




def reverse_words(text):
    reversed = []
    splitted = text.split(" ")
    
    for i in splitted:
        reversed.append(i[::-1])
        
    return " ".join(reversed)

print(reverse_words("This is an example!"))