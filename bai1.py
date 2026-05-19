print("--- EMERGENCY TRIAGE SYSTEM ---")
heart_rate = int(input("Enter patient's heart rate (bpm): "))

# Hệ thống phân loại ưu tiên
if heart_rate < 100:
    print("Priority: YELLOW - Abnormal. Monitor closely.")
elif heart_rate > 120:
    print("Priority: RED - Critical condition! Immediate action required.")
elif heart_rate < 60:
    print("Priority: BLUE - Bradycardia. Require ultrasound.")
else:
    print("Priority: GREEN - Stable. Please wait in the lobby.")

print("Triage process completed.")
# lỗi sai dấu phân biệt lớn nhỏ
# Trong cấu trúc if-elif-else,
# luồng thực thi hoạt động theo nguyên tắc:
# Kiểm tra lần lượt từ trên xuống, dừng lại
# ngay khi gặp điều kiện đúng.