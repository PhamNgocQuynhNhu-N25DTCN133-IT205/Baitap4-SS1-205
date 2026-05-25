print('--NHẬP THÔNG TIN CHUẨN HÓA DỮ LIỆU');
patient_id = input('Nhập mã bệnh nhân: ');
temp_body = float(input('Nhập nhiệt độ cơ thể: '));
heart_rate = int(input('Nhập nhịp tim: '));

print('--KẾT QUẢ CHUẨN HÓA DỮ LIỆU-- ');
print('Mã bệnh nhân:', patient_id);
print('Nhiệt độ cơ thể:',temp_body);
print('=> Kiểu dữ liệu hệ thống ghi nhân:', type(temp_body));
print('Nhịp tim:',heart_rate,'nhịp/phút');
print('=> Kiểu dữ liệu hệ thống ghi nhân:', type(heart_rate));
print('-----------------------------------');
print('Thông báo: Dữ liệu hợp lệ. Màn hình Monitor đã sẵn sàng kết nối!');