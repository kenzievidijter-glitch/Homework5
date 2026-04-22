#W5A31 
# Viết hàm tính tổng bình phương các số từ 1 đến n.
def tong_binh_phuong(n):
    tong=0
    for i in range(1, n+1):
        tong=tong+i**2
    return tong

assert tong_binh_phuong(3) == 14
assert tong_binh_phuong(5) == 55
assert tong_binh_phuong(0) == 0
assert tong_binh_phuong(1) == 1
assert tong_binh_phuong(10) == 385

print("All test cases passed!")
