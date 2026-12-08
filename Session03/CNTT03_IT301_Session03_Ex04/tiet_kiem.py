
def months_to_goal(balance, goal, monthly):
    # Đã đạt hoặc vượt mục tiêu
    if balance >= goal:
        return 0

    # Không thể đạt mục tiêu nếu không góp tiền
    if monthly <= 0:
        return None

    months = 0

    # Tiếp tục góp cho đến khi đạt mục tiêu
    while balance < goal:
        balance += monthly
        months += 1

    return months


print("Vừa đủ tiền:", months_to_goal(5000000, 5000000, 800000), "tháng")
print("Mục tiêu 5.000.000đ, đang có 1.000.000đ, góp 800.000đ/tháng:", months_to_goal(1000000, 5000000, 800000), "tháng")
print("Đã đủ tiền:", months_to_goal(6000000, 5000000, 800000), "tháng")
print("Góp 0đ mỗi tháng:", months_to_goal(1000000, 5000000, 0))
print("Mục tiêu 100 triệu, góp 50.000đ/tháng:", months_to_goal(0, 100000000, 50000), "tháng")
