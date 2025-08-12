from data.shifts_data import SHIFT_SLOTS, shifts

def nhap_thong_tin():
    print("\n--- Nhập ca làm ---")
    name = input("Tên nhân viên: ").strip()
    date = input("Ngày (YYYY-MM-DD): ").strip()

    print("Chọn khung giờ:")
    for k, v in SHIFT_SLOTS.items():
        print(f"{k}. {v[0]} - {v[1]}")
    try:
        slot = int(input("Nhập số khung giờ (1-4): ").strip())
    except ValueError:
        print("Vui lòng nhập số.")
        return

    if slot not in SHIFT_SLOTS:
        print("Khung giờ không hợp lệ!")
        return

    start, end = SHIFT_SLOTS[slot]
    shift = {"name": name, "date": date, "start": start, "end": end}
    shifts.append(shift)
    print("Đã thêm ca làm!")
