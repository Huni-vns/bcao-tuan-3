def main():
    with open("account.txt", "a", encoding="utf-8") as f:
        while True:
            username = input("Username: ")
            password = input("Password: ")
            email = input("Email: ")
            fullname = input("Họ và Tên: ")
            dob = input("Ngày/Tháng/Năm sinh (d/m/yyyy): ")

            line = f"{username},{password},{email},{fullname},{dob}\n"
            f.write(line)

            cont = input("Nhập tiếp account khác? (y/n): ")
            if cont.lower() != "y":
                break

if __name__ == "__main__":
    main()