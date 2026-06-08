students = [
    {"id": "SV001", "name": "Nguyen Van A", "math_score": 8.5, "physics_score": 7.0, "chemistry_score": 9.0, "avg":8.17, "ranking":"Giỏi"},
    {"id": "SV002", "name": "Tran Thi B", "math_score": 7.8, "physics_score": 8.2, "chemistry_score": 7.5, "avg":7.83, "ranking":"Khá"},
    {"id": "SV003", "name": "Le Van C", "math_score": 9.2, "physics_score": 8.8, "chemistry_score": 9.5, "avg":9.16, "ranking":"Giỏi"}
]

def display_students(student_list):
    print("\n-------------------------------------- DANH SÁCH SINH VIÊN ---------------------------------------")
    print(f"{'ID':<7} | {'Tên':<20} | {'Toán':<10} | {'Lý':<10} | {'Hóa':<10} | {'TB':<10} | {'Xếp loại'}")
    print("-" * 100)

    for student in student_list:
        avg_score = (student['math_score'] + student['physics_score'] + student['chemistry_score']) / 3
        if avg_score >= 8:
            grade = "Giỏi"
        elif avg_score >= 7:
            grade = "Khá"
        elif avg_score >= 5:
            grade = "Trung bình"
        else:
            grade = "Yếu"

        temp_data = {**student, "avg_score": avg_score, "grade": grade}
        print("{id:<7} | {name:<20} | {math_score:<10} | {physics_score:<10} | {chemistry_score:<10} | {avg_score:<10.2f} | {grade}".format_map(temp_data))
    print("-" * 100)

def add_student(student_list):
    new_id = input("Nhập mã sinh viên: ").strip().upper()
    for student in student_list:
        if student['id'] == new_id:
            print(f"Mã sinh viên {new_id} đã tồn tại! Vui lòng nhập mã khác.")
            return
    new_name = input("Nhập tên sinh viên: ").strip().title()
    new_math_score = float(input("Nhập điểm Toán: "))
    new_physics_score = float(input("Nhập điểm Lý: "))
    new_chemistry_score = float(input("Nhập điểm Hóa: "))

    if new_math_score < 0 or new_math_score > 10 or new_physics_score < 0 or new_physics_score > 10 or new_chemistry_score < 0 or new_chemistry_score > 10:
        print("Điểm số phải nằm trong khoảng từ 0 đến 10! Vui lòng nhập lại.")
        return
    new_student = {
        "id": new_id,
        "name": new_name,
        "math_score": new_math_score,
        "physics_score": new_physics_score,
        "chemistry_score": new_chemistry_score
    }
    student_list.append(new_student)
    print(f"Sinh viên {new_name} đã được thêm vào danh sách.")


def update_students(student_list):
    if not student_list:
        print("Chưa có dữ liệu sinh viên để cập nhật.")
        return

    student_id = input("Nhập mã sinh viên cần cập nhật:").strip().upper()
    found_student = None
    for student in student_list:
        if student['id'] == student_id:
            found_student = student
            break

    if found_student is None:
        print(f"Không tìm thấy sinh viên có mã {student_id}!")
        return

    new_math_score = float(input("Nhập điểm Toán mới: "))
    new_physics_score = float(input("Nhập điểm Lý mới: "))
    new_chemistry_score = float(input("Nhập điểm Hóa mới: "))

    found_student['math_score'] = new_math_score
    found_student['physics_score'] = new_physics_score
    found_student['chemistry_score'] = new_chemistry_score
    print(f"Điểm của sinh viên {found_student['name']} đã được cập nhật.")

def delete_student(student_list):
    print("\n --- XÓA SINH VIÊN ---")
    student_id = input("Nhập mã sinh viên cần xóa: ").strip().upper()
    found_student = None
    for student in student_list:
        if student['id'] == student_id:
            found_student = student
            break

    if found_student is None:
        print(f"Không tìm thấy sinh viên có mã {student_id}!")
        return

    student_list.remove(found_student)
    print(f"Sinh viên {found_student['name']} đã được xóa khỏi danh sách.")


def main():
    while True:
        choice = input('''========= HỆ THỐNG QUẢN LÍ DANH SÁCH SINH VIÊN ========
            1.Hiển thị danh sách sinh viên
            2.Tiếp nhận sinh viên
            3.Cập nhật sinh viên
            4.Xoá sinh viên
            5.Tìm kiếm sinh viên          
            6.Thống kê điểm trung bình sinh viên
            7.Phân loại học lực sinh viên
            8.Thoát
            Mời bạn chọn chức năng(1-8)
                   ''')
        
        match choice:
            case '1':
                print('Hiển thị danh sách sinh viên:')
                display_students(students)

            case '2':
                print('Tiếp nhận sinh viên:')
                add_student(students)
               
            case '3':
                print('Cập nhật sinh viên:')
                update_students(students)

            case '4':
                print('Xoá sinh viên:')
                delete_student(students)

            case '5':
                print('Tìm kiếm sinh viên:')

            case '6':
                print('Thống kê điểm trung bình sinh viên:')

            case '7':
                print('Phân loại học lực sinh viên:')

            case '8':
                print('Thoát chương trình!')

                break
            case '_':
                print()
main()