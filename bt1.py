# PHÂN TÍCH LỖI
# Trưởng khoa chửi là đúng rồi ạ :v bug này do logic sắp xếp điều kiện if-else bị sai thứ tự.

# Trace code với test case heart_rate = 135:
# - Lúc nhập vào, biến heart_rate mang giá trị 135.
# - Máy tính chạy tới dòng điều kiện đầu tiên: `if heart_rate > 100:`
# - Rõ ràng 135 > 100 là Đúng (True), nên nó chui ngay vào trong in ra dòng YELLOW.
# - Chạy xong lệnh in YELLOW, chương trình lập tức nhảy ra khỏi toàn bộ khối if-elif-else để đi tới dòng code cuối cùng (Triage process completed). 
# Mặc kệ các điều kiện bên dưới có đúng đi chăng nữa.

# Giải thích luồng thực thi "từ trên xuống dưới" của if-elif-else:
# - Theo em học, cấu trúc này hoạt động theo kiểu "tìm thấy chân ái đầu tiên là dừng". 
# Nó xét từ trên xuống dưới, hễ gặp điều kiện nào True ĐẦU TIÊN thì nó sẽ thực thi khối code của điều kiện đó, 
# và BỎ QUA toàn bộ các nhánh elif hay else còn lại. 

# Nguyên nhân khối RED bị bỏ qua hoàn toàn:
# - Giá trị 135 thỏa mãn cả 2 điều kiện: > 100 và > 120. 
# - Nhưng vì mình đặt cửa `> 100` nằm bên trên, nên hễ bệnh nhân nào > 120 thì cũng đã bị cửa `> 100` "hốt" mất rồi (vì > 120 thì chắc chắn > 100). 
# - Dẫn tới việc dòng `elif heart_rate > 120:` trở thành "dead code" (code chết), vĩnh viễn không bao giờ chương trình chạy tới được.

# SỬA LỖI
# - Hướng giải quyết là phải lọc điều kiện từ "khắt khe nhất" đến "lỏng dần". 
# - Mình chỉ cần đảo khối lệnh RED (nhịp tim > 120) lên kiểm tra đầu tiên là xong.

# Dưới đây là phần code em đã fix lại:


print("--- EMERGENCY TRIAGE SYSTEM ---")
heart_rate = int(input("Enter patient's heart rate (bpm): "))
if heart_rate > 120:
    print("Priority: RED - Critical condition! Immediate action required.")
    
elif heart_rate > 100:
    print("Priority: YELLOW - Abnormal. Monitor closely.")
    
elif heart_rate < 60:
    print("Priority: BLUE - Bradycardia. Require ultrasound.")
    
else:
    print("Priority: GREEN - Stable. Please wait in the lobby.")

print("Triage process completed.")