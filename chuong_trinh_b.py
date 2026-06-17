import os
import mysql.connector
from mysql.connector import Error


def doc_va_insert_db():  # tao ten ham
    # Tên bien
    file_path = "account.txt"

    # 1. Kiểm tra xem file account.txt có nằm đúng thư mục không
    if not os.path.exists(file_path):
        print(
            f" Không tìm thấy file '{file_path}'"
        )
        return
        # Đặt connection = None trước để dùng trong khối finally phía dưới. Nếu kh có dòng này khi kết nối thất bại, finally sẽ báo lỗi vì biến connection chưa được khai báo
    connection = None
    # Bắt đầu khối try — nếu có lỗi xảy ra bên trong, sẽ nhảy xuống except thay vì crash chương trình
    try:
        # 2. Kết nối đến MySQL Server (Hãy chỉnh sửa lại password cho đúng với máy của bạn)
        connection = mysql.connector.connect(
            host="localhost",
            user="root",  # Tài khoản mặc định của MySQL
            password="tao0biet",  # mk
            database="ttbuoi3",  # ten database
            charset="utf8" #set chữ về chữ 
        )

        if connection.is_connected():
            cursor = connection.cursor()

            # 3. Đọc dữ liệu từ file account.txt
            with open(file_path, "r", encoding="utf-8") as file: #with tự đông đóng file sau khi đọc xong
                lines = file.readlines()

            if not lines:
                print(f" File '{file_path}' đang trống, không có dữ liệu để nạp")
                return

            print(f" Tìm thấy {len(lines)} dòng dữ liệu. Đang tiến hành nạp vào MySQL...")

            # Câu lệnh SQL cấu hình chuẩn theo tên bảng và các cột bạn vừa tạo
            sql_insert_query = """
                INSERT INTO accounts (username, password, email, ho_va_ten, birthday) 
                VALUES (%s, %s, %s, %s, %s) """

            count = 0
            for line in lines:
                line = line.strip()  # Loại bỏ khoảng trắng thừa hoặc ký tự xuống dòng \n
                if not line:
                    continue  # Bỏ qua nếu gặp dòng trống

                # Tách thông tin dựa trên dấu phẩy ","
                data = line.split(",")

                # Đảm bảo dòng có cấu trúc hợp lệ (đủ 5 trường thông tin)
                if len(data) == 5:
                    val = (data[0], data[1], data[2], data[3], data[4])
                    cursor.execute(sql_insert_query, val)
                    count += 1
                else:
                    print(f" Bỏ qua dòng lỗi hoặc không đúng định dạng: {line}")

            # 4. Lưu lại (Commit) các thay đổi vào CSDL
            connection.commit()
            print(
                f"THÀNH CÔNG! Đã tự động đọc và nạp {count}/{len(lines)} tài khoản từ file vào bảng accounts."
            )

    except Error as e:
        print(f" Đã xảy ra lỗi khi kết nối hoặc thực thi SQL: {e}")

    finally:
        # 5. Đóng kết nối an toàn sau khi hoàn thành
        if connection and connection.is_connected():
            cursor.close()
            connection.close()
            print("Đã ngắt kết nối với MySQL an toàn.")


if __name__ == "__main__":
    doc_va_insert_db()

