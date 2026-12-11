# THIẾT KẾ DỮ LIỆU
# Tên biến         | Nội dung nhập          | Kiểu mong muốn
# patient_name     | Họ và tên bệnh nhân    | str
# patient_code     | Mã bệnh nhân           | str
# age              | Tuổi (năm)             | int
# body_temperature | Nhiệt độ cơ thể (°C)   | float
# heart_rate       | Nhịp tim (nhịp/phút)   | int
# weight           | Cân nặng (kg)          | float

# LUỒNG CHƯƠNG TRÌNH
# Chào bệnh nhân và hướng dẫn nhập từng mục rồi nhấn Enter.
# Hỏi họ tên, mã bệnh nhân, tuổi, nhiệt độ, nhịp tim và cân nặng.


# Khối khởi tạo
print("--- KIOSK KHAI BÁO Y TẾ ---")
print("Xin chào! Vui lòng nhập từng thông tin rồi nhấn Enter.")

# Khối thu thập dữ liệu
patient_name = input("Mời nhập họ và tên, ví dụ Nguyễn Văn An: ")
patient_code = input("Mời nhập mã bệnh nhân, ví dụ BN1024: ")
age_text = input("Mời nhập tuổi, chỉ gõ số nguyên, ví dụ 28: ")
body_temperature_text = input("Mời nhập nhiệt độ (°C), chỉ gõ số, dùng dấu chấm nếu có phần lẻ, ví dụ 37.5: ")
heart_rate_text = input("Mời nhập nhịp tim (nhịp/phút), chỉ gõ số nguyên, ví dụ 85: ")
weight_text = input("Mời nhập cân nặng (kg), chỉ gõ số, dùng dấu chấm nếu có phần lẻ, ví dụ 62.5: ")

# Khối xử lý ép kiểu
age = int(age_text)
body_temperature = float(body_temperature_text)
heart_rate = int(heart_rate_text)
weight = float(weight_text)

# Khối hiển thị

print("--- PHIẾU KHÁM BỆNH ĐIỆN TỬ ---")
print("Họ và tên:", patient_name)
print("Mã bệnh nhân:", patient_code)
print("Tuổi:", age)
print("Nhiệt độ cơ thể:", body_temperature, "°C")
print("Nhịp tim:", heart_rate, "nhịp/phút")
print("Cân nặng:", weight, "kg")


print("--- LOG HỆ THỐNG ---")
print("patient_name:", type(patient_name))
print("patient_code:", type(patient_code))
print("age:", type(age))
print("body_temperature:", type(body_temperature))
print("heart_rate:", type(heart_rate))
print("weight:", type(weight))
