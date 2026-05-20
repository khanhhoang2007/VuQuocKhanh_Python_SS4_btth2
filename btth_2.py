day = 1
week_total = 0
count = 0
while day <= 7:
    total = float(input(f"Nhập doanh thu ngày {day}: "))
    week_total += total
    
    if total >= 5000000:
        count += 1
        
    day += 1
    
print("BÁO CÁO DOANH THU TUẦN RIKKEI STORE")
print(f"Tổng doanh thu cả tuần: {week_total:,.0f} VNĐ")
average_total = week_total / (day - 1)
print(f"Doanh thu trung bình mỗi ngày {average_total:,.0f} VNĐ")
print(f"Số ngày đạt doanh thu mục tiêu (>5,000,000 VNĐ): {2} ngày")