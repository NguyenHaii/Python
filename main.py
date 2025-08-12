from modules.input_shift import nhap_thong_tin
from modules.check_conflict import check_trung_lich
from modules.plot_schedule import ve_bieu_do
from modules.statistics import thong_ke

def menu():
    while True:
        print("\n===== MENU =====")
        print("1. Nhập thông tin")
        print("2. Check trùng lịch")
        print("3. Vẽ biểu đồ")
        print("4. Thống kê nhân viên")
        print("5. Thoát")

        choice = input("Chọn: ").strip()
        if choice == "1":
            nhap_thong_tin()
        elif choice == "2":
            check_trung_lich()
        elif choice == "3":
            ve_bieu_do()
        elif choice == "4":
            thong_ke()
        elif choice == "5":
            print("Tạm biệt!")
            break
        else:
            print("Lựa chọn không hợp lệ!")

if __name__ == "__main__":
    menu()
