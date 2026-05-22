password = "123456"
max_try = 0

while max_try < 3:
    input_password = input("Nhập mật khẩu: ")

    if input_password == password:
        print("Đăng nhập thành công!")
        break
    else:
        max_try += 1
        print("Mật khẩu sai, vui lòng nhập lại!")

if max_try == 3:
    print("Tài khoản đã bị khóa!")