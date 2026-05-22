order = float(input("Nhập vào đơn giá của sản phẩm: "))
quantity = float(input("Nhập số lượng muốn mua: "))

total = order * quantity
if total >= 1000000:
    total = total*0.9
else:
    total = total
print(f"Số tiền khách phải thanh toán là:{total}")