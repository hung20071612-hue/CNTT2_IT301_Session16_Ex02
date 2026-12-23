"""Chương trình menu dòng lệnh lịch hẹn khám Vinmec. Chạy: python main.py"""
from lich_hen import make_schedule, switch, benchmark


def show_menu():
    """Có sẵn. In menu chính."""
    print()
    print("===== VINMEC - LỊCH HẸN KHÁM =====")
    print("1. Xem lịch hẹn")
    print("2. Thêm lịch hẹn")
    print("3. Gọi bệnh nhân tiếp theo")
    print("4. Chọn giải pháp")
    print("5. Đo so sánh hai giải pháp")
    print("6. Thoát")


def main():
    """Vòng lặp menu; bắt đầu với giải pháp 2; lỗi dữ liệu in "Lỗi: <thông báo>"."""
    lich = make_schedule()
    while True:
        show_menu()
        lua_chon = input("Chọn chức năng (1-6): ").strip()
        if lua_chon == "1":
            ds = lich.snapshot()
            if not ds:
                print("Không còn lịch hẹn")
            else:
                for stt, (gio, ma) in enumerate(ds, 1):
                    print(f"{stt}. {gio} | {ma}")
        elif lua_chon == "2":
            ma = input("Mã hẹn: ")
            gio = input("Giờ khám (HH:MM): ")
            try:
                vi_tri = lich.add(ma, gio)
                print(f"Đã thêm, đứng thứ {vi_tri} trong lịch")
            except ValueError as loi:
                print(f"Lỗi: {loi}")
        elif lua_chon == "3":
            try:
                gio, ma = lich.pop_next()
                print(f"Mời bệnh nhân {ma} (hẹn {gio})")
            except ValueError as loi:
                print(f"Lỗi: {loi}")
        elif lua_chon == "4":
            chon_gp = input("Chọn giải pháp (1 hoặc 2): ").strip()
            try:
                lich = switch(lich, chon_gp)
                print(f"Đang dùng giải pháp {chon_gp}")
            except ValueError as loi:
                print(f"Lỗi: {loi}")
        elif lua_chon == "5":
            print("n | giải pháp 1 (ms) | giải pháp 2 (ms)")
            for n, ms_v1, ms_v2 in benchmark():
                print(f"{n} | {ms_v1:.1f} | {ms_v2:.1f}")
        elif lua_chon == "6":
            print("Tạm biệt!")
            break
        else:
            print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 6.")


if __name__ == "__main__":
    main()
