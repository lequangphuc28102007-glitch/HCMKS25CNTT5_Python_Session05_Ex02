branch_count = int(input("Nhập số lượng chi nhánh: "))
month_count = 3

result = ""

for branch in range(1, month_count + 1):
    result = result + f"chi nhánh {branch}:\n"
    for month in range(1, month_count + 1):

        revenue = int(
            input(f"Nhập doanh thu Chi nhánh {branch}, tháng {month}: ")
        )
        
        result = result + f"tháng {month}: {revenue} triệu đồng\n"

print(result)