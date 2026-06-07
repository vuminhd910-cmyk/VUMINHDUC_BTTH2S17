import sys
from functools import reduce

product_list = [
    "P01-Tai Nghe Bluetooth-550000-4.5",
    "P02-Chuột Không Dây-250000-4.8",
    "P03-Bàn Phím Cơ-850000-4.5"
]

def parse_product(prod_str):
    try:
        parts = prod_str.split('-')
        if len(parts) != 4:
            raise IndexError
        
        id_sp, name, price_str, rating_str = parts
        
        if not price_str.isdigit():
            raise ValueError
            
        return {
            "id": id_sp,
            "name": name,
            "price": int(price_str),
            "rating": float(rating_str)
        }
    except IndexError:
        try:
            err_id = prod_str.split('-')[0]
        except IndexError:
            err_id = "Không xác định"
        print(f"Bỏ qua sản phẩm [{err_id}] do sai cấu trúc dữ liệu.")
        return None
    except ValueError:
        try:
            err_id = prod_str.split('-')[0]
        except IndexError:
            err_id = "Không xác định"
        print(f"Bỏ qua sản phẩm [{err_id}] do lỗi dữ liệu kiểu số.")
        return None

def display_labels(list_data):
    print("\n--- DANH SÁCH TEM NHÃN ---")
    template = "Mã: {id:<10} | Tên: {name:<20} | Giá: {formatted_price} VND | Rating: {rating}*"
    
    for prod_str in list_data:
        prod_data = parse_product(prod_str)
        if prod_data:
            prod_data["formatted_price"] = f"{prod_data['price']:,}"
            print(template.format_map(prod_data))

def smart_sort(list_data):
    print("\n--- SẮP XẾP SẢN PHẨM ---")
    
    valid_products = []
    for prod_str in list_data:
        prod_data = parse_product(prod_str)
        if prod_data:
            valid_products.append((prod_str, prod_data))
            
    valid_products.sort(key=lambda item: (-item[1]["rating"], item[1]["price"]))
    
    global product_list
    product_list = [item[0] for item in valid_products]
    
    print("Đã sắp xếp thành công! Cập nhật danh sách:")
    for idx, prod_str in enumerate(product_list, 1):
        print(f"{idx}. {prod_str}")

def calculate_total_value(list_data):
    print("\n--- TỔNG GIÁ TRỊ KHO ---")
    
    prices = []
    for prod_str in list_data:
        prod_data = parse_product(prod_str)
        if prod_data:
            prices.append(prod_data["price"])
            
    if len(prices) == 0:
        print("Tổng giá trị các mặt hàng hiện tại là: 0 VND.")
        return 0
        
    total_value = reduce(lambda x, y: x + y, prices)
    print(f"Tổng giá trị các mặt hàng hiện tại là: {total_value:,} VND.")
    return total_value

def main():
    while True:
        print("""
============= E-COMMERCE ANALYTICS =============
1. Hiển thị tem nhãn sản phẩm (format_map & F-String)
2. Sắp xếp sản phẩm thông minh (sort key)
3. Tính tổng giá trị kho hàng (reduce)
4. Đóng hệ thống
================================================""")
        
        choice_input = input("Chọn chức năng (1-4): ").strip()
        if not choice_input.isdigit():
            print("Lựa chọn không hợp lệ, lựa chọn phải là số dương từ 1 đến 4")
            continue
            
        choice = int(choice_input)
        
        match choice:
            case 4:
                print("Đang đóng hệ thống phân tích. Tạm biệt!")
                sys.exit(0)
            case 1:
                display_labels(product_list)
            case 2:
                smart_sort(product_list)
            case 3:
                calculate_total_value(product_list)
            case _:
                print("Lựa chọn nằm ngoài phạm vi 1-4, vui lòng nhập lại")

if __name__ == "__main__":
    main() 