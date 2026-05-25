name = input("Nhap ten benh nhan: ")
birth_year = int(input("Nhap nam sinh: "))
days = int(input("Nhap so ngay bi benh: "))
temperature = float(input("Nhap nhiet do (°C): "))
cost = float(input("Nhap chi phi kham: "))

current_year = 2026

if name == "" or birth_year < 1900 or birth_year > current_year \
   or days < 0 or temperature < 30 or temperature > 45 or cost <= 0:
    print("Du lieu khong hop le")
    exit()

age = current_year - birth_year
extra_fee = cost * 0.1
total_cost = cost + extra_fee

if temperature > 38 and days > 3:
    status = "Nguy hiem"
elif temperature > 38:
    status = "Sot cao"
elif temperature > 37.5:
    status = "Sot nhe"
else:
    status = "Binh thuong"

if status == "Nguy hiem":
    if age > 60:
        priority = "Cap cuu"
    else:
        priority = "Uu tien cao"
else:
    priority = "Binh thuong"

cost_level = "Cao" if total_cost > 500000 else "Thap"

print("\n--- KET QUA ---")
print("Ten:", name)
print("Tuoi:", age)
print("Nhiet do:", temperature,"°C")
print("So ngay benh:", days)

print("\nTinh trang:", status)
print("Muc do uu tien:", priority)

print("\nTong chi phi:", total_cost,"VND")
print("Muc chi phi:", cost_level)