"""Chương trình menu dòng lệnh chốt ca KiotViet. Chạy: python main.py"""
from chot_ca import make_catalog, make_sales, close_fast, add_sale, benchmark

SIZES = (500, 1000, 2000)


def show_menu():
    """Có sẵn. In menu chính."""
    print()
    print("===== KIOTVIET - CHỐT CA BÁN HÀNG =====")
    print("1. Xem danh mục đầu ca")
    print("2. Ghi giao dịch bán")
    print("3. Chốt ca")
    print("4. Đo bản cũ và bản mới")
    print("5. Thoát")


def main():
    """Vòng lặp menu: đọc lựa chọn 1-5; lỗi dữ liệu in 'Lỗi: <thông báo>'."""

    catalog = make_catalog()
    sales = make_sales()

    while True:
        show_menu()
        choice = input("Nhập lựa chọn: ")

        match choice:
            case "1":
                print("\n--- DANH MỤC ĐẦU CA ---")
                for item in catalog:
                    print(f"{item[0]:04d} | {item[1]} | tồn {item[2]}")

            case "2":
                code_text = input("Nhập mã hàng: ")
                quantity_text = input("Nhập số lượng: ")

                try:
                    code, quantity = add_sale(sales, code_text, quantity_text)
                    print(f"Đã ghi giao dịch {len(sales)}: {code:04d} x {quantity}.")
                except ValueError as error:
                    print(f"Lỗi: {error}")

            case "3":
                stocks, rejected = close_fast(catalog, sales)

                print("\n--- KẾT QUẢ CHỐT CA ---")
                for i in range(len(catalog)):
                    print(f"{catalog[i][0]:04d} | {catalog[i][1]} | còn {stocks[i]}")

                if rejected:
                    print("Giao dịch bị từ chối: " + ", ".join(map(str, rejected)))
                else:
                    print("Không có giao dịch bị từ chối.")

            case "4":
                print("\nn | bản cũ (ms) | bản mới (ms)")

                rows = benchmark(SIZES)

                for n, old_time, new_time in rows:
                    print(f"{n} | {old_time:.3f} | {new_time:.3f}")

            case "5":
                print("Đã chốt sổ. Tạm biệt!")
                break

            case _:
                print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.")


if __name__ == "__main__":
    main()