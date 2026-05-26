# =====================================================
# PHÂN TÍCH LỖI HỆ THỐNG TÍNH QUỸ LƯƠNG
# =====================================================

# -----------------------------------------------------
# PHÂN TÍCH LỖI
# -----------------------------------------------------

# Chương trình không bị lỗi cú pháp.
# Vòng lặp cũng chạy đúng 3 lần.
#
# Tuy nhiên kết quả cuối cùng bị sai logic.

# -----------------------------------------------------
# NGUYÊN NHÂN LỖI
# -----------------------------------------------------

# Trong code cũ:

# for employee_number in range(1, 4):
#
#     total_budget = 0
#
#     salary = int(input(...))
#
#     total_budget = total_budget + salary

# Biến total_budget bị đặt BÊN TRONG vòng lặp.
#
# Điều này khiến:
# - Mỗi lần lặp mới
# - total_budget lại bị reset về 0
#
# Vì vậy:
# - Không thể cộng dồn dữ liệu cũ
# - Chỉ giữ lại lương của lần nhập cuối cùng

# -----------------------------------------------------
# TRACE CODE
# -----------------------------------------------------

# Lần 1:
# total_budget = 0
# salary = 5000000
# total_budget = 0 + 5000000
# total_budget = 5000000

# Lần 2:
# total_budget = 0   <-- reset
# salary = 4000000
# total_budget = 0 + 4000000
# total_budget = 4000000

# Lần 3:
# total_budget = 0   <-- reset tiếp
# salary = 6000000
# total_budget = 0 + 6000000
# total_budget = 6000000

# Kết quả cuối cùng:
# 6000000

# -----------------------------------------------------
# LỖI LOGIC KINH ĐIỂN
# -----------------------------------------------------

# Đây là lỗi:
# "Khởi tạo biến cộng dồn sai vị trí"

# Quy tắc đúng:
# - Biến cộng dồn phải được tạo TRƯỚC vòng lặp
# - Không được reset bên trong loop

# =====================================================
# SOURCE CODE ĐÃ SỬA
# =====================================================

print('--- PHẦN MỀM TÍNH TỔNG QUỸ LƯƠNG ---')


total_budget = 0

for employee_number in range(1, 4):
    print("Đang xử lý nhân viên số:", employee_number)
    salary = int(input("Nhập mức lương (VNĐ): "))
    total_budget = total_budget + salary

print("--- KẾT QUẢ ---")
print("TỔNG NGÂN SÁCH CẦN CHUẨN BỊ LÀ:",
      total_budget,
      "VNĐ");