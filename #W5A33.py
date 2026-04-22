#W5A33
#Viết hàm smart_taxi_fare(car_type, start_hour, km, wait_minutes) tính tổng tiền taxi theo quy tắc giá mở cửa
#và giá theo km của từng loại xe. Giá mở cửa là 10.000đ, giá theo km như sau:
#- Xe 4 chỗ: 12.000đ/km
#- Xe 7 chỗ: 15.000đ/km
#- Xe 16 chỗ: 20.000đ/km
#Ngoài ra, nếu khách hàng phải chờ thì sẽ tính thêm tiền chờ là 200đ/phút. 
# Nếu khách hàng đi vào giờ cao điểm (từ 6h đến 9h sáng và từ 4h đến 7h tối) thì sẽ phải trả thêm 20% tổng tiền.
def smart_taxi_fare(car_type, start_hour, km, wait_minutes):
    if car_type == 4:
        fare = 10000 + 12000 * km
    elif car_type == 7:
        fare = 10000 + 15000 * km
    elif car_type == 16:
        fare = 10000 + 20000 * km
    else:
        return "Loại xe không hợp lệ"
    
    fare += wait_minutes * 200
    
    if (6 <= start_hour < 9) or (16 <= start_hour < 19):
        fare *= 1.2
        
    return int(fare)

assert smart_taxi_fare(4, 7, 10, 5) == 157200
print("All test cases passed!")