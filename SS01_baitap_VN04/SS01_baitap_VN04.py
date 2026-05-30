id_patient = int(input("Nhập mã bệnh nhân: "))
body_temperature = float(input("Nhiệt độ cơ thể của bệnh nhân: "))
heart_rate = int(input("Nhịp tim của bệnh nhân: "))


print("----- KẾT QUẢ CHUẨN ĐOÁN DỮ LIỆU -----")
print("Mã bệnh nhân: BN",id_patient)
print("Nhiệt độ cơ thể: ",body_temperature, "độ C")
print(" => Kiểu dữ liệu hệ thống ghi nhận: <class 'float'>")
print("Nhịp tim: ",heart_rate, "nhịp/phút")
print(" => Kiểu dữ liệu hệ thống ghi nhận: <class 'int'>")
print("------------------------------")
print("Thông báo: Dữ liệu hợp lệ. Màn hình monitor sẵn sàng kết nối!")