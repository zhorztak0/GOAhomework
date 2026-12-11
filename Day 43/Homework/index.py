def count_positives_sum_negatives(arr):
    if len(arr) == 0:
        return []
    
    count = 0
    sum = 0
    
    for i in arr:
        if i > 0:
            count += 1
        elif i < 0:
            sum += i
    
    return[count,sum]

print(count_positives_sum_negatives([1, 2, 3, 4, 5, 6, 7, 8, 9, 10, -11, -12, -13, -14, -15]))



def litres(time):
    return int(time//2)

print(litres(3))



def is_even(n): 
    if n % 2 == 0:
        return True
    else:
        return False

print(is_even(2))



def hero(bullets, dragons):
    if bullets >= dragons * 2:
        return True
    else:
        return False

print(hero(10,5))



def double_integer(i):
    return i * 2

print(double_integer(2))