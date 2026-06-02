# ===================== NHẬP THÔNG TIN ===================
shop_name_default = input("Nhập tên shop: ")
product_name_default = input("Nhập tên sản phẩm: ")
product_description_default = input("Nhập mô tả sản phẩm: ")
category_default = input("Nhập danh mục sản phẩm: ")
keywords_default = input("Nhập danh sách từ khóa (cách nhau bởi dấu phẩy): ")
# =======================================================


# ================= Chuẩn hóa thông tin cơ bản ===========
shop_name_final = shop_name_default.strip()
product_name_final = product_name_default.strip().title()
product_description_final = product_description_default.strip()
length_product_description = len(product_description_final)
category_final = category_default.strip().lower()
while "  " in category_final:
    category_final = category_final.replace("  ", " ")
# =======================================================


# ============= PHẦN CHUẨN HÓA TỪ KHÓA =================
keywords_clean = keywords_default.replace(",", " ")
keywords_final = ", ".join(keywords_clean.split())
# =======================================================


# ============= PHẦN KIỂM TRA DỮ LIỆU ĐẦU VÀO ==========
input_valid = True

if shop_name_final == "":
    print("Tên shop không được bỏ trống")
    input_valid = False

if product_description_final == "":
    print("Mô tả sản phẩm không được rỗng")
    input_valid = False
# =======================================================


def show_result():
    print("\n---------------------- KẾT QUẢ ----------------------")
    print(f"   Tên shop: {shop_name_final}")
    print(f"   Tên sản phẩm: {product_name_final}")
    print(f"   Mô tả sản phẩm: {product_description_final}")
    print(f"   Độ dài mô tả: {length_product_description}")
    print(f"   Danh mục sản phẩm: {category_final}")
    print(f"   Danh sách từ khóa: {keywords_final}")
    print(f"   Số lượng từ khóa: {len(keywords_final.split(', '))}")
    print(f"   Mô tả (Chữ Thường): {product_description_final.lower()}")
    print(f"   Mô tả (Chữ Hoa): {product_description_final.upper()}")
    print("-----------------------------------------------------\n")


if input_valid:
    show_result()

discount_codes = []

while True:
    print("+" + "-"*60 + "+")
    print(f"|{'HỆ THỐNG QUẢN LÝ SẢN PHẨM THƯƠNG MẠI ĐIỆN TỬ':^60}|")
    print("+" + "-"*60 + "+")
    print(f"|{'    1. Nhập dữ liệu sản phẩm và xem báo cáo thống kê':<60}|")
    print(f"|{'    2. Chuẩn hóa tên Shop':<60}|")
    print(f"|{'    3. Kiểm tra mã giảm giá hợp lệ':<60}|")
    print(f"|{'    4. Tìm kiếm và thay thế từ khóa trong mô tả':<60}|")
    print(f"|{'    5. Thoát chương trình':<60}|")
    print("+" + "-"*60 + "+" + "\n")

    user_choose_str = input("Nhập lựa chọn của bạn: ")

    # Bẫy 4: không phải số
    if not user_choose_str.isdigit():
        print("Sai định dạng. Vui lòng nhập lại!\n")
        continue
    else:
        user_choose_int = int(user_choose_str)

    # Bẫy 3: ngoài khoảng 1-5
    if user_choose_int < 1 or user_choose_int > 5:
        print("Lựa chọn không hợp lệ. Vui lòng chọn lại!\n")
        continue

    match user_choose_int:
        case 1:
            # ===================== NHẬP THÔNG TIN ===================
            shop_name_default = input("Nhập tên shop: ")
            product_name_default = input("Nhập tên sản phẩm: ")
            product_description_default = input("Nhập mô tả sản phẩm: ")
            category_default = input("Nhập danh mục sản phẩm: ")
            keywords_default = input("Nhập danh sách từ khóa (cách nhau bởi dấu phẩy): ")
            # =======================================================


            # ================= Chuẩn hóa thông tin cơ bản ===========
            shop_name_final = shop_name_default.strip()
            product_name_final = product_name_default.strip().title()
            product_description_final = product_description_default.strip()
            length_product_description = len(product_description_final)
            category_final = category_default.strip().lower()
            while "  " in category_final:
                category_final = category_final.replace("  ", " ")
            # =======================================================


            # ============= PHẦN CHUẨN HÓA TỪ KHÓA =================
            keywords_clean = keywords_default.replace(",", " ")
            keywords_final = ", ".join(keywords_clean.split())
            # =======================================================


            # ============= PHẦN KIỂM TRA DỮ LIỆU ĐẦU VÀO ==========
            input_valid = True

            if shop_name_final == "":
                print("Tên shop không được bỏ trống")
                input_valid = False

            if product_description_final == "":
                print("Mô tả sản phẩm không được rỗng")
                input_valid = False
            # =======================================================

            if input_valid:
                show_result()

        case 2:
            print(f"Tên shop ban đầu: {shop_name_final}")

            shop_name_normalized = shop_name_final.strip().lower()
            while "  " in shop_name_normalized:
                shop_name_normalized = shop_name_normalized.replace("  ", " ")
            shop_name_normalized = shop_name_normalized.replace(" ", "-")

            if not shop_name_normalized.startswith("shop-"):
                shop_name_normalized = "shop-" + shop_name_normalized

            print(f"Tên shop sau khi chuẩn hóa: {shop_name_normalized}")

        case 3:
            new_discount_code = input("Nhập mã giảm giá cần kiểm tra: ")

            # Bẫy: rỗng
            if new_discount_code.strip() == "":
                print("Mã giảm giá không được rỗng")

            # Bẫy: có khoảng trắng
            elif " " in new_discount_code:
                print("Mã giảm giá không được chứa khoảng trắng")

            # Bẫy: độ dài không hợp lệ
            elif not (6 <= len(new_discount_code) <= 12):
                print("Mã giảm giá phải có độ dài từ 6 đến 12 ký tự")

            # Bẫy: không viết hoa toàn bộ
            elif new_discount_code != new_discount_code.upper():
                print("Mã giảm giá phải được viết hoa toàn bộ")

            # Bẫy: chứa ký tự không hợp lệ
            elif not new_discount_code.isalnum():
                print("Mã giảm giá chỉ được chứa chữ cái và chữ số")

            # Bẫy: không bắt đầu bằng SALE
            elif not new_discount_code.startswith("SALE"):
                print("Mã giảm giá phải bắt đầu bằng chuỗi SALE")

            else:
                print("Mã giảm giá hợp lệ")
                discount_codes.append(new_discount_code)
                print(f"Danh sách mã giảm giá hiện tại: {', '.join(discount_codes)}")

        case 4:
            search_value = input("Nhập từ khóa cần tìm: ")

            found_index = product_description_final.find(search_value)
            if found_index != -1:
                replace_value = input("Nhập từ khóa thay thế: ")
                count = product_description_final.count(search_value)

                product_description_final = product_description_final.replace(search_value, replace_value)

                print(f"Số lần xuất hiện của từ khóa: {count}")
                print(f"Mô tả sau khi thay thế: {product_description_final}")
            else:
                print(f"Không tìm thấy từ khóa '{search_value}' trong mô tả!")

        case 5:
            print("Thoát chương trình!")
            break