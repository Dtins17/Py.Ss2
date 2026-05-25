# PHÂN TÍCH VÀ THIẾT KẾ GIẢI PHÁP

# * Phân tích Input/Output:
#   - Input:
#     + Họ và tên bệnh nhân: Kiểu chuỗi (String).
#     + Tuổi bệnh nhân: Nhập từ bàn phím, xử lý kiểm tra giá trị bằng hàm thuần túy.
#   - Output:
#     + Nếu dữ liệu lỗi: Hiện thông báo lỗi cụ thể và dừng chương trình, không in phiếu.
#     + Nếu dữ liệu chuẩn: Xuất Phiếu khám bệnh chứa Tên, Tuổi và Nơi phòng khám cần đến.

# * Đề xuất giải pháp (Không dùng cấu trúc bắt lỗi try-except):
#   - Do không dùng try-except để bắt lỗi khi nhập chữ vào ô tuổi, chúng ta sẽ ép kiểu hoặc kiểm tra chuỗi nhập vào bằng hàm có sẵn của Python là `.isdigit()`.
#     + Hàm `input_age_str.isdigit()` sẽ trả về True nếu toàn bộ ký tự nhập vào là số tự nhiên (0, 1, 2...), và trả về False nếu có chứa chữ hoặc dấu âm (-).
#   - Tầng 1: Kiểm tra tính hợp lệ của dữ liệu (Validation)
#     + Kiểm tra tên: Dùng `.strip()` để xóa khoảng trắng đầu cuối. Nếu bằng rỗng `""` -> Tên lỗi.
#     + Kiểm tra tuổi: Nếu tuổi KHÔNG PHẢI là số (`isdigit() == False`), hoặc sau khi chuyển thành số mà lớn hơn 150 -> Tuổi lỗi. (Vì `isdigit()` đã chặn sẵn số âm nên ta chỉ cần check giới hạn trên 150).
#   - Tầng 2: Phân luồng y tế (Business Logic)
#     + Khi vượt qua Tầng 1, dùng cấu trúc `if-elif-else` cơ bản để chia 3 nhánh tuổi: < 6, >= 80, và từ 6 đến 79.

# * Thiết kế thuật toán (Pseudocode tinh chỉnh):
#   Nhập name_input, age_input_str
#   name_cleaned = name_input.strip()
  
#   IF (name_cleaned bằng rỗng) HOẶC (age_input_str không phải là số) HOẶC (chuyển age_input_str thành số > 150) THEN
#       In cảnh báo "LỖI: Dữ liệu không hợp lệ!"
#       Kết thúc chương trình
#   ELSE
#       Tuổi hợp lệ, chuyển age = int(age_input_str)
#       IF age < 6 THEN kết quả = "Phòng Nhi"
#       ELSE IF age >= 80 THEN kết quả = "Phòng Lão khoa"
#       ELSE kết quả = "Khám thường"
#       END IF
#       In Phiếu khám bệnh
#   END IF


print("=== HỆ THỐNG KHỞI TẠO & PHÂN LUỒNG BỆNH ÁN SỐ ===")

input_name = input("Nhập họ và tên bệnh nhân: ")
input_age_str = input("Nhập tuổi bệnh nhân: ")
cleaned_name = input_name.strip()
if cleaned_name == "" or not input_age_str.isdigit() or int(input_age_str) > 150:
    print("\n-------------------------------------------------------------")
    print("[LỖI]: Tên không hợp lệ hoặc Tuổi nằm ngoài phạm vi con người (0-150)!")
    print("Hệ thống đã chặn dữ liệu rác. Không thể khởi tạo phiếu khám.")
    print("-------------------------------------------------------------")
else:
    input_age = int(input_age_str)
    
    if input_age < 6:
        triage_result = "ƯU TIÊN: Bệnh nhi - Chuyển thẳng phòng khám Nhi."
    elif input_age >= 80:
        triage_result = "ƯU TIÊN: Người cao tuổi - Hỗ trợ xe lăn, chuyển phòng khám Lão khoa."
    else:
        triage_result = "KHÁM THƯỜNG: Vui lòng lấy số thứ tự và chờ tới lượt tại sảnh."

    print("\n=============================================================")
    print("             PHIẾU KHÁM BỆNH ĐIỆN TỬ (PHÒNG KHÁM SỨC KHỎE VÀNG)             ")
    print("=============================================================")
    print(f" - Họ và tên bệnh nhân : {cleaned_name}")
    print(f" - Tuổi bệnh nhân      : {input_age} tuổi")
    print(f" - Kết quả phân luồng  : {triage_result}")
    print("=============================================================")
    print("* Chú ý: Phiếu có giá trị trong ngày, vui lòng đến đúng phòng chức năng.")
