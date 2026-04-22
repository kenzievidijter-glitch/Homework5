#W5A30 
#Viết hàm tính hệ số nhị thức C(n, k)
def he_nhi_thuc(n, k):
    if k>n:
        return 0
    if k==0 or k==n:
        return 1
    tu=1
    mau1=1
    mau2=1
    for i in range (1, n+1):
        tu=tu*i
    for i in range (1, k+1):
        mau1=mau1*i
    for i in range (1, n-k+1):
        mau2=mau2*i 
    return tu//(mau1*mau2)

assert he_nhi_thuc(5, 2) == 10
assert he_nhi_thuc(10, 3) == 120
assert he_nhi_thuc(7, 0) == 1
assert he_nhi_thuc(7, 7) == 1
assert he_nhi_thuc(6, 8) == 0

print("All test cases passed!" )
