name_patient = input('Nhập họ và tên của bệnh nhân: ').strip();
age_patient = int(input('Nhập tuổi của bệnh nhân: '));

print("---PHIẾU KHÁM BỆNH---");
print("Họ và Tên: ",name_patient);
print("Tuổi: ",age_patient);

if name_patient == "":
    print("LỖI: Tên không hợp lệ")

if age_patient < 6 and age_patient >= 0:
    print("ƯU TIÊN: Bệnh nhi - Chuyển thẳng phòng khám Nhi.");
elif age_patient >= 80 and age_patient <= 150:
    print("ƯU TIÊN: Người cao tuổi - Hỗ trợ xe lăn, chuyển phòng khám Lão khoa.");
elif age_patient >= 6 and age_patient < 80:
    print("KHÁM THƯỜNG: Vui lòng lấy số thứ tự và chờ tới lượt tại sảnh.");
else:
    print("LỖI: Tuổi nằm ngoài phạm vi con người (0-150)!");
