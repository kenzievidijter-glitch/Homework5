#W5A23 
#Viết hàm quadratic_roots_count(a, b, c) trả về số nghiệm thực của phương trình a*x^2 + b*x + c = 0.
def quadratic_roots_count(a, b, c):
    denta= b**2- 4*a*c
    if denta>0:
        return 2
    elif denta==0:
        return 1
    else:
        return 0

assert quadratic_roots_count(1, -3, 2) == 2
assert quadratic_roots_count(1, -2, 1) == 1 
assert quadratic_roots_count(1, 0, 1) == 0
assert quadratic_roots_count(1, -5, 6) == 2
assert quadratic_roots_count(1, -4, 4) == 1

print("All test cases passed!")