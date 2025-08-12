import matplotlib.pyplot as plt
from data.shifts_data import shifts, SHIFT_SLOTS

def ve_bieu_do():
    if not shifts:
        print("Chưa có dữ liệu.")
        return

    print("\n--- Vẽ biểu đồ lịch làm việc ---")
    dates = sorted(set(s["date"] for s in shifts))
    names = sorted(set(s["name"] for s in shifts))

    fig, ax = plt.subplots(figsize=(10, 5))

    colors = {1: "skyblue", 2: "lightgreen", 3: "orange", 4: "pink"}

    for idx, shift in enumerate(shifts):
        slot_num = [k for k, v in SHIFT_SLOTS.items() if v[0] == shift["start"]][0]
        ax.barh(shift["name"], 1, left=slot_num, color=colors[slot_num],
                label=f"{shift['date']} {shift['start']} - {shift['end']}")

    ax.set_xlabel("Shift Slot")
    ax.set_ylabel("Employee")
    ax.set_title("Work Schedule")
    ax.set_xticks(range(1, 5))
    ax.set_xticklabels([f"{v[0]}-{v[1]}" for v in SHIFT_SLOTS.values()])
    plt.show()
