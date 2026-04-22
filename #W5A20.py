#W5A20 
# Viết hàm detect_number_type(s) trả về 'int' nếu s là số nguyên, 'float' nếu là số thực, ngược lại 'neither'.
def detect_number_type(s):
    if s.isdigit():
        return "int"
    try:        
        float(s)
        return "float" 
    except ValueError:
        return "neither"

assert detect_number_type("123") == "int"
assert detect_number_type("3.14") == "float"
assert detect_number_type("-5") == "float"
assert detect_number_type("abc") == "neither"
assert detect_number_type("0") == "int"

print("All test cases passed!")
