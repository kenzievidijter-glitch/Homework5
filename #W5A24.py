#W5A24 
#Viết hàm are_collinear(x1,y1,x2,y2,x3,y3) kiểm tra ba điểm có thẳng hàng hay không
def are_collinear(x1, y1, x2, y2, x3, y3):
    canh_1=((x2-x1)**2 + (y2-y1)**2)**0.5
    canh_2=((x3-x2)**2 + (y3-y2)**2)**0.5
    canh_3=((x3-x1)**2 + (y3-y1)**2)**0.5
    if canh_1 + canh_2 == canh_3 or canh_1 + canh_3 == canh_2 or canh_2 + canh_3 == canh_1:
        return True
    else:
        return False

assert are_collinear(0, 0, 1, 1, 2, 2) == True
assert are_collinear(0, 0, 1, 1, 1, 0) == False
assert are_collinear(1, 2, 2, 3, 3, 4) == True
assert are_collinear(0, 0, 0, 1, 1, 0) == False
assert are_collinear(0, 0, 2, 2, 4, 4) == True

print("All test cases passed!")
