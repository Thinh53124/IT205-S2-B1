"""
- Phân tích lỗi:
    - Luồng thực thi đang tính từ trên xuống () ưu tiên vàng trước nếu đạt điều kiện)
    - Luồng thực thi của  if-elif-else là từ trên xuống dưới, nếu đạt điều kiện sẽ dừng và bỏ qua phía dưới
    => Bệnh nhân có nhịp tim 135 nhịp/phút (thuộc mức Nguy kịch - Đỏ) vì điều kiện (cảnh báo - Vàng) đạt điều kiện nên bỏ
    qua đỏ ở phía dưới

"""

print(" -- EMERGENCY TRIAGE SYSTEM -")
heart_rate = int(input("Enter patient's heart rate (bpm): "))

if heart_rate > 120:
    print("Priority: RED - Critical condition! Immediate action required.")
elif heart_rate > 100:
    print("Priority: YELLOW - Abnormal. Monitor closely.")
elif heart_rate < 60:
    print("Priority: BLUE - Bradycardia. Require ultrasound.")
else:
    print("Priority: GREEN - Stable. Please wait in the lobby.")

print("Triage process completed.")
