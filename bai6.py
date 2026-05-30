

patient_name = input("Nhap ten benh nhan: ")

gender = input("Nhap gioi tinh: ")

birth_year = int(input("Nhap nam sinh: "))

phone_number = input("Nhap so dien thoai: ")

email_address = input("Nhap email: ")

symptom = input("Nhap trieu chung ban dau: ")

medical_fee = float(input("Nhap chi phi kham: "))



print("Ten        :", patient_name, type(patient_name))
print("Gioi tinh  :", gender, type(gender))
print("Nam sinh   :", birth_year, type(birth_year))
print("Dien thoai :", phone_number, type(phone_number))
print("Email      :", email_address, type(email_address))
print("Trieu chung:", symptom, type(symptom))
print("Chi phi    :", medical_fee, "VND", type(medical_fee))