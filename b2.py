total_revenue = 0
target_revenue = 0

for i in range(1, 8):
    revenue = int(input(f"Nhập doanh thu Ngày {i}: "))
    total_revenue += revenue

    if revenue >= 5000000:
        target_revenue += 1

average_revenue = total_revenue / 7

print("\n--- BÁO CÁO DOANH THU TUẦN RIKKEI STORE ---")
print("Tổng doanh thu cả tuần:", total_revenue, "VND")
print("Doanh thu trung bình mỗi ngày:", int(average_revenue), "VND")
print("Số ngày đạt doanh thu mục tiêu (>= 5,000,000 VND):", target_revenue, "ngày")