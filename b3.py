total_product = 0
box = 0

quantity = 1    

while quantity != 0:
    quantity = int(input("Nhập số lượng sản phẩm trong thùng: "))

    if quantity < 0:
        print("Số lượng không hợp lệ, bỏ qua thùng này!")

    elif quantity > 0:
        total_product += quantity
        box += 1

print("Tổng số thùng hàng hợp lệ đã đếm:", box)
print("Tổng số lượng sản phẩm thu được:", total_product)