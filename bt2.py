# PHÂN TÍCH LỖI
# Giám đốc tuýt còi là chuẩn luôn rồi ạ, bug này liên quan đến việc dùng sai toán tử logic nghiêm trọng, suýt nữa là gây nguy hiểm cho người hiến máu.

# * Toán tử logic đang bị sử dụng sai:
# - Trong code hiện tại đang dùng toán tử `or` (HOẶC). 
# - Quy định y khoa yêu cầu phải thỏa mãn ĐỒNG THỜI cả 2 điều kiện, tức là phải dùng toán tử `and` (VÀ).

# * Trace code với test case: donor_age = 16, donor_weight = 55
# - Máy tính nhận vào: donor_age = 16, donor_weight = 55.
# - Chạy tới dòng check: `if donor_age >= 18 or donor_weight >= 50:`
# - Máy sẽ tách ra làm 2 vế để tính toán:
#   + Vế 1: `donor_age >= 18` -> `16 >= 18` là Sai (False).
#   + Vế 2: `donor_weight >= 50` -> `55 >= 50` là Đúng (True).
# - Kết hợp lại bằng toán tử `or`: `False or True` kết quả cuối cùng lại ra **True**!
# - Vì kết quả tổng là True nên chương trình nhảy thẳng vào nhánh `if`, in ra dòng ELIGIBLE (Đủ điều kiện). Cho nên bạn học sinh 16 tuổi kia mới lọt lưới được.

# * Giải thích sự khác biệt giữa toán tử `and` và `or`:
# - Toán tử `or` (HOẶC): Chỉ cần **một trong các vế** đúng là cả biểu thức sẽ đúng. Nó chỉ sai khi tất cả các vế cùng sai. Dùng cái này ở đây nghĩa là "Chỉ cần đủ tuổi HOẶC đủ cân là được hiến", dẫn đến việc người 22 tuổi nặng 45kg cũng lọt qua vì thỏa mãn vế tuổi.
# - Toán tử `and` (VÀ): Bắt buộc **tất cả các vế** phải cùng đúng thì cả biểu thức mới đúng. Chỉ cần một vế bị sai là cả biểu thức ăn "False" ngay lập tức. Đây mới là thứ chúng ta cần để bắt học sinh 16 tuổi hay người nhẹ cân dừng lại.

# SỬA LỖI
# - Em sẽ đổi toán tử `or` thành `and`.
# - Tiện thể theo yêu cầu, em viết lại code để hệ thống báo rõ lý do tại sao không đủ điều kiện cho tình nguyện viên dễ hiểu luôn nhé.


print("--- BLOOD DONOR SCREENING SYSTEM ---")
donor_age = int(input("Enter donor's age: "))
donor_weight = float(input("Enter donor's weight (kg): "))

if donor_age >= 18 and donor_weight >= 50:

    print("Result: ELIGIBLE. Please proceed to the blood donation room.")
else:
    print("Result: NOT ELIGIBLE. Thank you for your interest.")
    print("Reason(s) for rejection:")

    if donor_age < 18:
        print("- Age must be 18 or older (Current: " + str(donor_age) + ")")
    if donor_weight < 50:
        print("- Weight must be 50 kg or more (Current: " + str(donor_weight) + " kg)")

print("Screening process completed.")