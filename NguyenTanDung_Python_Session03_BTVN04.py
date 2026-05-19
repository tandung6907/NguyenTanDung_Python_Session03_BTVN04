# PHÂN TÍCH INPUT/OUTPUT:
#   Input : số nguyên do HR nhập (có thể âm, 0, hoặc dương)
#   Output: nếu hợp lệ (> 0) -> thông báo thành công + kết thúc
#           nếu không hợp lệ  -> thông báo lỗi + yêu cầu nhập lại
#
# EDGE CASES:
#   - Bẫy 1: nhập 0  -> không hợp lệ, báo lỗi
#   - Bẫy 2: nhập âm -> không hợp lệ, báo lỗi
#
# SO SÁNH 2 GIẢI PHÁP VÒNG LẶP VALIDATION:
#
#   Giải pháp A – while True + break:
#       while True:
#           nhập số
#           if hợp lệ: break
#           else: in lỗi
#       -> Ngắn gọn, phổ biến trong Python, nhưng điều kiện
#         thoát nằm bên trong thân vòng lặp, hơi kém trực quan.
#
#   Giải pháp B – while điều kiện (đã chọn):
#       employee_count = 0
#       while employee_count <= 0:
#           nhập số
#           if không hợp lệ: in lỗi
#       --> Điều kiện lặp rõ ràng ngay đầu vòng lặp,
#         gần với ngôn ngữ tự nhiên hơn, dễ đọc hơn cho
#         người mới. Phù hợp với yêu cầu nghiệp vụ bài này.
#
#   -> CHỌN GIẢI PHÁP B vì dễ hiểu và sát nghiệp vụ hơn.

print("--- HỆ THỐNG KHAI BÁO NHÂN SỰ MỚI ---")

employee_count = 0  # Khởi tạo để điều kiện while chạy lần đầu

while employee_count <= 0:
    employee_count = int(input("\nVui lòng nhập số lượng nhân sự mới trong tháng này: "))

    if employee_count <= 0:
        print("[Lỗi] Số lượng không hợp lệ! Vui lòng nhập một con số lớn hơn 0.")

# Chỉ đến đây khi employee_count > 0
print(f"\n[THÀNH CÔNG] Đã ghi nhận yêu cầu cấp phát tài sản cho {employee_count} nhân sự mới!")
print("--- CHƯƠNG TRÌNH KẾT THÚC ---")