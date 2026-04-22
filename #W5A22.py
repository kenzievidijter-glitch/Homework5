#W5A22
#  Viết hàm sum_halves(s) nhận chuỗi 6 chữ số và trả về tổng của hai số 3 chữ số đầu và 3 chữ số cuối.
def sum_halves(s):
    ba_so_dau= int(s[:3])
    ba_so_cuoi= int(s[3:])
    return ba_so_dau + ba_so_cuoi


assert sum_halves("123456") == 579
assert sum_halves("000000") == 0
assert sum_halves("999999") == 1998
assert sum_halves("123321") == 444
assert sum_halves("111111") == 222

print("All test cases passed!")
