#W5A34
#Viết hàm sum_1_to_n(n) trả về tổng các số x từ 1 đến n, nếu x có các chữ số đôi một khác nhau
#Nếu n ≤ 0 thì trả về 0
def sum_1_to_n(n):
    if n<=0:
        return 0
    total_sum=0
    for x in range(1, n+1):
        str_x= str(x)
        if len(set(str_x))==len(str_x):
            total_sum+=x
    return total_sum

assert sum_1_to_n(10) == 55
print("All test cases passed!" )