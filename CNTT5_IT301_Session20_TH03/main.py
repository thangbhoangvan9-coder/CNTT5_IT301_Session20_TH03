"""Chương trình menu dòng lệnh lọc sản phẩm theo giá Nguyễn Kim. Chạy: python main.py"""
from loc_gia import make_catalog, money, check_price, in_range, below, at_least, suggest, add_product


def show_menu():
    """Có sẵn. In menu chính."""
    print()
    print("===== NGUYỄN KIM - LỌC SẢN PHẨM THEO GIÁ =====")
    print("1. Xem danh mục")
    print("2. Lọc theo giá")
    print("3. Gợi ý theo ngân sách")
    print("4. Thêm sản phẩm")
    print("5. Thoát")


def show_rows(rows):
    """Có sẵn. In từng dòng "1. NK1007 | Nồi chiên không dầu | 2.490.000đ" và dòng tổng."""
    for k, (price, code, name) in enumerate(rows, 1):
        print("%d. %s | %s | %s" % (k, code, name, money(price)))
    print("Có %d sản phẩm" % len(rows))


def _format_suggestion(item):
    """Định dạng một dòng gợi ý sản phẩm hoặc 'không có'."""
    if item is None:
        return "không có"
    price, code, name = item
    return "%s | %s | %s" % (code, name, money(price))


def filter_menu(catalog):
    """Menu phụ lọc giá: 1 trong khoảng, 2 dưới mức giá, 3 từ mức giá trở lên, 4 quay lại."""
    print("1. Trong khoảng giá")
    print("2. Dưới mức giá")
    print("3. Từ mức giá trở lên")
    print("4. Quay lại")
    choice = input("Chọn cách lọc (1-4): ").strip()

    if choice == "4":
        return

    if choice not in {"1", "2", "3"}:
        print("Lỗi: Lựa chọn lọc phải từ 1 đến 4")
        return

    try:
        if choice == "1":
            low = check_price(input("Giá từ: "))
            high = check_price(input("Giá đến: "))
            rows = in_range(catalog, low, high)
        elif choice == "2":
            limit = check_price(input("Giá tối đa: "))
            rows = below(catalog, limit)
        else:
            limit = check_price(input("Giá tối thiểu: "))
            rows = at_least(catalog, limit)
    except ValueError as exc:
        print("Lỗi: %s" % exc)
        return

    show_rows(rows)


def main():
    """Vòng lặp menu: đọc lựa chọn 1-5; lỗi dữ liệu in "Lỗi: <thông báo>"."""
    catalog = make_catalog()
    codes = {item[1] for item in catalog}

    while True:
        show_menu()
        choice = input("Chọn chức năng (1-5): ").strip()

        if choice == "1":
            show_rows(catalog)
        elif choice == "2":
            filter_menu(catalog)
        elif choice == "3":
            try:
                budget = check_price(input("Ngân sách: "))
            except ValueError as exc:
                print("Lỗi: %s" % exc)
                continue
            affordable, over_budget = suggest(catalog, budget)
            print("Vừa túi tiền nhất: %s" % _format_suggestion(affordable))
            print("Rẻ nhất vượt ngân sách: %s" % _format_suggestion(over_budget))
        elif choice == "4":
            price_text = input("Giá: ")
            code = input("Mã sản phẩm: ").strip()
            name = input("Tên sản phẩm: ").strip()
            try:
                added_item, pos = add_product(catalog, codes, price_text, code, name)
            except ValueError as exc:
                print("Lỗi: %s" % exc)
                continue
            print("Đã thêm %s ở vị trí %d" % (added_item[1], pos + 1))
        elif choice == "5":
            print("Danh mục có %d sản phẩm. Tạm biệt!" % len(catalog))
            break
        else:
            print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.")


if __name__ == "__main__":
    main()