# Chương trình sẽ kiểm tra các điều kiện if/elif từ trên xuống dưới
# Khi gặp điều kiện đầu tiên đúng (True), khối lệnh bên trong sẽ được thực thi và các điều kiện phía sau sẽ bị bỏ qua.
# Nếu không có điều kiện nào đúng thì else sẽ được thực hiện.

# red bị bỏ qua là do khối lệnh if ở bên trên đã được thực thi vậy nên những khối lệnh ở dưới đều bị bỏ qua
# Sửa code

print(" -- EMERGENCY TRIAGE SYSTEM -- ")
heart_rate = int(input("Enter patient's heart rate (bpm): "))

# Hệ thống phân loại ưu tiên
if heart_rate > 120:
    print("Priority: RED - Critical condition! Immediate action required.")
elif heart_rate > 100:
    print("Priority: YELLOW - Abnormal. Monitor closely.")
elif heart_rate < 60:
    print("Priority: BLUE - Bradycardia. Require ultrasound.")
else:
    print("Priority: GREEN - Stable. Please wait in the lobby.")

print("Triage process completed.")
