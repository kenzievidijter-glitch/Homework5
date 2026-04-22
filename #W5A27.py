#W5A27
# Viết hàm trả về số lượng chữ số khác 0 trong n số nguyên nhập vào từ bàn phím (một list)
def dem_chu_so_khac_0(n):
    count=0
    for i in n:
        if i!=0:
            count+=1
    return count

assert dem_chu_so_khac_0([1, 0, 2, 3, 0]) == 3
assert dem_chu_so_khac_0([0, 0, 0]) == 0
assert dem_chu_so_khac_0([1, 2, 3, 4, 5]) == 5
assert dem_chu_so_khac_0([]) == 0
assert dem_chu_so_khac_0([0, 1, 0, 2, 0, 3]) == 3
 
print("All test cases passed!")