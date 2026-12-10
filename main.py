"""Chương trình menu dòng lệnh công thức khuyến mãi Haravan. Chạy: python main.py"""
from cong_thuc import Shop, money, eval_v1, eval_v2, set_formula, promo_prices, benchmark

SIZES = (1000, 2000, 4000)


def show_menu():
    """Có sẵn. In menu chính."""
    print()
    print("===== HARAVAN - CÔNG THỨC KHUYẾN MÃI =====")
    print("1. Xem giá khuyến mãi")
    print("2. Đổi công thức")
    print("3. Thử công thức với một giá")
    print("4. Đo so sánh hai giải pháp")
    print("5. Thoát")


def main():
    """Vòng lặp menu: đọc lựa chọn 1-5; lỗi dữ liệu in "Lỗi: <thông báo>"."""
    shop = Shop()

    while True:
        show_menu()
        choice = input("Chọn chức năng (1-5): ").strip()

        match choice:
            case "1":
                print(f"Công thức: {shop.formula}")

                for code, name, original, promo in promo_prices(shop):
                    print(
                        f"{code} | {name} | "
                        f"{money(original)} -> {money(promo)}"
                    )

            case "2":
                text = input("Nhập công thức mới: ")

                try:
                    formula = set_formula(shop, text)
                    print(f"Đã áp dụng: {formula}")
                except ValueError as error:
                    print(f"Lỗi: {error}")

            case "3":
                method = input("Chọn giải pháp (1 hoặc 2): ").strip()

                match method:
                    case "1" | "2":
                        formula = input("Nhập công thức: ")
                        price_text = input("Nhập giá gốc: ").strip()

                        try:
                            price = int(price_text)

                            if price < 0:
                                raise ValueError(
                                    "Giá gốc phải là số nguyên không âm"
                                )

                            if method == "1":
                                result = eval_v1(formula, price)
                            else:
                                result = eval_v2(formula, price)

                            print(f"Kết quả: {money(result)}")

                        except ValueError as error:
                            print(f"Lỗi: {error}")

                    case _:
                        print("Lựa chọn không hợp lệ.")

            case "4":
                print("n | Giải pháp 1 (ms) | Giải pháp 2 (ms)")

                for n, time_v1, time_v2 in benchmark(SIZES):
                    print(f"{n} | {time_v1:.3f} | {time_v2:.3f}")

            case "5":
                print("Đã lưu công thức. Tạm biệt!")
                break

            case _:
                print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.")


if __name__ == "__main__":
    main()
