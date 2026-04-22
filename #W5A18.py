#W5A18 
#VIết hàm kiểm tra một số có phải số đối xứng không, xử lý trên dữ liệu kiểu số nguyên.
def so_soi_xung(n):
    doi_xung= str(n)
    if doi_xung== doi_xung[::-1]:
        return True
    else:
        return False
assert so_soi_xung(12321) == True
assert so_soi_xung(12345) == False
assert so_soi_xung(1) == True
assert so_soi_xung(123321) == True
assert so_soi_xung(123456) == False

print("All test cases passed!")
