from data.shifts_data import shifts, SHIFT_SLOTS

def thong_ke():
    if not shifts:
        print("Chưa có dữ liệu.")
        return

    date = input("Nhập ngày cần thống kê (YYYY-MM-DD): ").strip()
    counts = {k: 0 for k in SHIFT_SLOTS.keys()}

    for shift in shifts:
        if shift["date"] == date:
            for k, v in SHIFT_SLOTS.items():
                if shift["start"] == v[0]:
                    counts[k] += 1

    print(f"\nThống kê số lượng nhân viên ngày {date}:")
    for k, v in SHIFT_SLOTS.items():
        print(f"{v[0]} - {v[1]}: {counts[k]} nhân viên")
