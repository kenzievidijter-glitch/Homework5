#W5A21 
# Viết hàm is_one_product_of_others(a, b, c) trả về True nếu một trong ba số bằng tích của hai số còn lại
def is_one_product_of_others(a, b, c):
    return a == b * c or b == a * c or c == a * b

assert is_one_product_of_others(2, 3, 6) == True
assert is_one_product_of_others(1, 5, 5) == True
assert is_one_product_of_others(2, 2, 5) == False
assert is_one_product_of_others(0, 4, 0) == True
assert is_one_product_of_others(-1, 2, -2) == True

print("All test cases passed!")