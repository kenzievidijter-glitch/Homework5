#W5A32 
# Viết chương trình tính tổng 2 số được nhập theo biểu thức a + b từ bàn phím (Sử dụng hàm eval)
a,b = map(int, input().split())
ket_qua= eval("a+b")
print("Tổng của hai số là:", ket_qua)

