#W5A17
#Viết hàm kiểm tra một số có phải số chính phương hay không? Hàm trả về kiểu bool, có tham số là một số nguyên x.

def so_chinh_phuong(x):
    if x<0:
        return False
    for i in range(0, int(x**0.5)+1):
        if i*i==x:
            return True
    return False

assert so_chinh_phuong(0) == True
assert so_chinh_phuong(1) == True
assert so_chinh_phuong(4) == True
assert so_chinh_phuong(9) == True
assert so_chinh_phuong(16) == True

print("All test cases passed!")