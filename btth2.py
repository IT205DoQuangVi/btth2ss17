import functools

product_list = [
    "P01-Tai Nghe Bluetooth-550000-4.5",
    "P02-Chuột Không Dây-250000-4.8",
    "P03-Bàn Phím Cơ-850000-4.5"
]


def display_labels():
    global product_list

    print("--- DANH SÁCH TEM NHÃN ---")

    for item in product_list:
        try:
            value = item.split("-")

            data = {
                "id": value[0],
                "name": value[1],
                "price": f"{int(value[2]):,}",
                "rating": value[3]
            }

            template = (
                "Mã: {id:<10} | "
                "Tên: {name:<20} | "
                "Giá: {price} VND | "
                "Rating: {rating}*"
            )

            print(template.format_map(data))

        except IndexError:
            print(f"Bỏ qua sản phẩm {value[0]} do sai cấu trúc dữ liệu")
        except ValueError:
            print(f"Bỏ qua sản phẩm {value[0]} do dữ liệu giá không hợp lệ")


def sort_key(product):
    try:
        value = product.split("-")

        if len(value) < 4:
            return (999, 999999999)

        price = value[2]
        rating = value[3]

        if not price.isdigit():
            return (999, 999999999)

        return (-float(rating), int(price))

    except (ValueError, IndexError):
        return (999, 999999999)


def sort_products():
    global product_list

    product_list.sort(key=sort_key)

    print("--- SẮP XẾP SẢN PHẨM ---")
    print("Đã sắp xếp thành công! Cập nhật danh sách:")

    for index, item in enumerate(product_list, 1):
        print(f"{index}. {item}")


def calculate_total_inventory():
    global product_list

    prices = []

    for item in product_list:
        try:
            value = item.split("-")

            if len(value) < 4:
                print(f"Bỏ qua sản phẩm {value[0]} do sai cấu trúc dữ liệu")
                continue

            if not value[2].isdigit():
                print(f"Bỏ qua sản phẩm {value[0]} do giá tiền không hợp lệ")
                continue

            prices.append(int(value[2]))

        except IndexError:
            print("Phát hiện sản phẩm lỗi dữ liệu")
        except ValueError:
            print("Phát hiện sản phẩm lỗi dữ liệu")

    total = functools.reduce(
        lambda accumulator, current: accumulator + current,
        prices,
        0
    )

    print("--- TỔNG GIÁ TRỊ KHO ---")
    print(f"Tổng giá trị các mặt hàng hiện tại là: {total:,} VND.")


while True:
    print("""
============= E-COMMERCE ANALYTICS =============
1. Hiển thị tem nhãn sản phẩm (format_map & F-String)
2. Sắp xếp sản phẩm thông minh (sort key)
3. Tính tổng giá trị kho hàng (reduce)
4. Đóng hệ thống
================================================
""")

    while True:
        try:
            choice = int(input("Chọn chức năng (1-4): "))

            if 1 <= choice <= 4:
                break

            print("Vui lòng chọn từ 1 đến 4!")
        except ValueError:
            print("Vui lòng chọn từ 1 đến 4!")

    match choice:
        case 1:
            display_labels()

        case 2:
            sort_products()

        case 3:
            calculate_total_inventory()

        case 4:
            print("Đóng hệ thống thành công!")
            break