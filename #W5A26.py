#W5A26 
# Viết hàm trả về a XOR b
def xor(a, b):
    return (a and not b) or (not a and b)

assert xor(True, True) == False
assert xor(True, False) == True
assert xor(False, True) == True
assert xor(False, False) == False

print("All test cases passed!")