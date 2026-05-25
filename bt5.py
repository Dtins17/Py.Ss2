# patient_name -> "Nhap ho ten..." -> str
# patient_age -> "Nhap tuoi..." -> int
# spo2_level -> "Nhap SpO2 (VD: 98)..."  -> int
# heart_rate -> "Nhap nhip tim (VD: 75)..." -> int
# has_insurance -> "Co BHYT khong (yes/no)..."  -> str

# 1. Nhap du lieu tu nguoi dung
# 2. Kiem tra du lieu co hop le khong (so am, sai yes/no)
# 3. Phan luong y khoa:
#    - Do: spo2 < 90 OR heart_rate > 120
#    - Vang: spo2 90-95 OR heart_rate 100-120
#    - Xanh: con lai
# 4. Tinh vien phi:
#    - age < 6 or age >= 80 -> 0
#    - co BHYT -> giam 50%
#    - con lai -> 100%
# 5. In ket qua:
#    - Phieu kham
#    - Log he thong

# "Nhap tuoi (VD: 25): "
# "Nhap SpO2 (VD: 98): "
# "Nhap nhip tim (VD: 75): "
# "Ban co BHYT khong? (chi nhap 'yes' hoac 'no'): "

# ----- NHAP DU LIEU -----
patient_name = input("Nhap ho ten benh nhan: ")

patient_age = int(input("Nhap tuoi (VD: 25): "))
spo2_level = int(input("Nhap SpO2 (VD: 98): "))
heart_rate = int(input("Nhap nhip tim (VD: 75): "))
has_insurance = input("Ban co BHYT khong? (chi nhap 'yes' hoac 'no'): ").lower()


# ----- KIEM TRA DU LIEU -----
if patient_age < 0 or spo2_level < 0 or heart_rate < 0 or (has_insurance != "yes" and has_insurance != "no"):
    print("Du lieu nhap vao khong hop le")
    exit()


# ----- PHAN LUONG Y KHOA -----
if spo2_level < 90 or heart_rate > 120:
    triage = "DO - CAP CUU"
elif 90 <= spo2_level <= 95 or 100 <= heart_rate <= 120:
    triage = "VANG - THEO DOI"
else:
    triage = "XANH - KHAM THUONG"


# ----- TINH VIEN PHI -----
base_fee = 500000

if patient_age < 6 or patient_age >= 80:
    final_fee = 0
elif has_insurance == "yes":
    final_fee = base_fee * 0.5
else:
    final_fee = base_fee


# ----- IN PHIEU KHAM -----
print("\n===== PHIEU KHAM BENH DIEN TU =====")
print("Ten benh nhan:", patient_name)
print("Tuoi:", patient_age)
print("SpO2:", spo2_level)
print("Nhip tim:", heart_rate)

print("\n>>> PHAN LUONG:", triage)
print(">>> TAM UNG VIEN PHI:", int(final_fee), "VND")


# ----- LOG HE THONG -----
print("\n===== SYSTEM LOG =====")
print("patient_name:", type(patient_name))
print("patient_age:", type(patient_age))
print("spo2_level:", type(spo2_level))
print("heart_rate:", type(heart_rate))
print("has_insurance:", type(has_insurance))