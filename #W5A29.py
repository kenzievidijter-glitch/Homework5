#W5A29 
#Viết hàm trả về giá trị lớn nhất và nhỏ nhất của ba số a,b,c dưới dạng list [max, min].
def tim_max_min(a, b, c):
    max_value = max(a, b, c)
    min_value = min(a, b, c)
    return [max_value, min_value]

assert tim_max_min(3, 1, 2) == [3, 1]
assert tim_max_min(-5, 0, 5) == [5, -5]
assert tim_max_min(7, 7, 7) == [7, 7]
assert tim_max_min(10, 20, 15) == [20, 10]
assert tim_max_min(-1, -2, -3) == [-1, -3]

print("All test cases passed!")
