# ----- INPUT -----
# age: tuoi benh nhan (int)
# blood_pressure: huyet ap tam thu (int)
# blood_sugar: duong huyet (int)

# ----- OUTPUT -----
# - DU DIEU KIEN PHAU THUAT
# - TU CHOI PHAU THUAT
# - Du lieu nhap vao khong hop le

# GIAI PHAP LUA CHON: NESTED IF
# Ly do:
# - Co the chi ra loi cu the (tuoi, huyet ap, duong huyet)
# - Phu hop bai toan y te (can ro rang, tranh sai sot)
# Nhuoc diem:
# - Code dai hon, nhieu if long nhau

age = int(input("Nhap tuoi: "))
blood_pressure = int(input("Nhap huyet ap tam thu: "))
blood_sugar = int(input("Nhap duong huyet: "))

if age < 0 or blood_pressure < 0 or blood_sugar < 0:
    print("Du lieu nhap vao khong hop le")

else:

    if age < 75:

        if 90 <= blood_pressure <= 140:

            if blood_sugar < 150:
                print("DU DIEU KIEN PHAU THUAT")
            else:
                print("TU CHOI PHAU THUAT - Duong huyet qua cao")

        else:
            print("TU CHOI PHAU THUAT - Huyet ap khong an toan")

    else:
        print("TU CHOI PHAU THUAT - Tuoi vuot gioi han")