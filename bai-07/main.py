"""Chương trình menu dòng lệnh báo cáo bán chạy FPT Shop. Chạy: python main.py"""
from ban_chay import make_sales, sales_report, add_sale, benchmark


def show_menu():
    """Có sẵn. In menu chính."""
    print()
    print("===== FPT SHOP - MẪU MÁY BÁN CHẠY =====")
    print("1. Xem báo cáo bán chạy")
    print("2. Thêm dòng bán")
    print("3. Đo bản cũ và bản mới")
    print("4. Thoát")


def main():
    """Vòng lặp menu dùng sales_report (bản mới)."""
    sales = make_sales()
    while True:
        show_menu()
        lua_chon = input("Chọn chức năng (1-4): ").strip()
        if lua_chon == "1":
            dong_bao_cao = sales_report(sales)
            if not dong_bao_cao:
                print("Chưa có dòng bán")
            else:
                for dong in dong_bao_cao:
                    print(dong)
        elif lua_chon == "2":
            ma = input("Mã mẫu máy: ")
            so_luong = input("Số lượng: ")
            so_dong = add_sale(sales, ma, so_luong)
            print(f"Đã thêm dòng {so_dong}")
        elif lua_chon == "3":
            print("n | bản cũ (ms) | bản mới (ms)")
            for n, ms_cu, ms_moi in benchmark():
                print(f"{n} | {ms_cu:.1f} | {ms_moi:.1f}")
        elif lua_chon == "4":
            print("Tạm biệt!")
            break
        else:
            print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 4.")


if __name__ == "__main__":
    main()
