from data.shifts_data import shifts

def check_trung_lich():
    print("\n--- Kiểm tra trùng lịch ---")
    found = False
    for i in range(len(shifts)):
        for j in range(i + 1, len(shifts)):
            if (
                shifts[i]["date"] == shifts[j]["date"] and
                shifts[i]["start"] == shifts[j]["start"] and
                shifts[i]["end"] == shifts[j]["end"]
            ):
                print(f"Trùng lịch: {shifts[i]['name']} và {shifts[j]['name']} "
                      f"({shifts[i]['date']} {shifts[i]['start']} - {shifts[i]['end']})")
                found = True
    if not found:
        print("Không có ca làm nào bị trùng.")
