students = [
    {
        "student_id": "RA001",
        "name": "Nguyễn Văn A",
        "math_score": 8.5,
        "english_score": 7.0,
    },
    {
        "student_id": "RA002",
        "name": "Trần Thị B",
        "math_score": 9.0,
        "english_score": 9.5,
    },
]


# Hiển thị danh sách học viên
def display_students(student_list):
    print("Danh sách nhân viên")
    for index, value in enumerate(student_list, start=1):
        print(
            f"{index}. Mã: {value["student_id"]:<8} | Tên: {value["name"]:<15} | Toán: {value["math_score"]:<8} | Anh: {value["english_score"]:<8}"
        )


# Kiểm tra id của sinh viên
def find_student_by_id(student_list, id_input):
    for i in student_list:
        if id_input == i["student_id"]:
            return True
    return False


# Kiểm tra tên sinh viên
def validate_name(name_input):
    if not name_input.strp():
        return False
    else:
        return True


# Kiểm tra điểm sinh viên
def validate_score(score_input):
    if score_input >= 0 and score_input <= 10:
        return True
    else:
        return False


# Thêm học viên mới
def add_student(student_list):
    new_student = {}
    while True:
        new_student["student_id"] = input("Nhập mã học viên: ").strip().upper()
        if find_student_by_id(students, new_student["student_id"]):
            print("Mã học viên đã tồn tại, vui lòng nhập mã khác!")
            continue
        break

    while True:
        new_student["name"] = input("Nhập tên học viên: ").strip().title()
        if not validate_name(new_student["name"]):
            print("Không để trống tên nhân viên")
            continue

        new_student["math_score"] = int(input("Nhập điểm Toán: "))
        if not validate_score(new_student["math_score"]):
            print("Điểm không hợp lệ")
            continue

        new_student["english_score"] = int(input("Nhập điểm Anh: "))
        if not validate_score(new_student["english_score"]):
            print("Điểm không hợp lệ")
            continue
        break

    student_list.append(new_student)
    print("Thêm sinh viên thành công")


# Cập nhập điểm thi theo mã học viên
def update_score(student_list):
    student_id = input("Nhập mã sinh viên cần cập nhật: ")
    if not find_student_by_id(students, student_id):
        print(f"Không tìm thấy học viên mang mã {student_id}")
        return

    student_update = {}

    while True:
        student_update["math_score"] = int(input("Nhập điểm Toán mới: "))
        if not validate_score(student_update["math_score"]):
            print("Điểm không hợp lệ")
            continue

        student_update["english_score"] = int(input("Nhập điểm Anh mới: "))
        if not validate_score(student_update["english_score"]):
            print("Điểm không hợp lệ")
            continue
        break

    for i in student_list:
        if i["student_id"] == student_id:
            i.update(student_update)
            break

    print("Cập nhật điểm thành công")


# Hàm xếp loại
def get_rank(average_score):
    rank = None
    if average_score > 8.0:
        rank = "Giỏi"
        return rank
    elif average_score >= 6.5 and average_score < 8.0:
        rank = "Khá"
        return rank
    elif average_score >= 5.0 and average_score < 6.5:
        rank = "Trung bình"
        return rank
    else:
        rank = "Yếu"
        return rank


# Đánh giá học lực
def evaluate_students(student_list):
    print("Danh sách xếp loại: ")
    for i in student_list:
        avg_score = 0
        avg_score = (i["math_score"] + i["english_score"]) / 2

        print(
            f"Mã: {i["student_id"]:<8} | Tên: {i["name"]:<15} | ĐTB: {avg_score:<8} | Xếp loại: {get_rank(avg_score):<8}"
        )


# Menu
while True:
    choice = input("""
===== HỆ THỐNG QUẢN LÝ ĐIỂM THI RIKKEI ACADEMY =====
1. Hiển thị danh sách học viên
2. Thêm học viên mới
3. Cập nhật điểm thi theo mã học viên
4. Đánh giá học lực của toàn bộ học viên
5. Thoát chương trình

Mời nhập lựa chọn
""")

    if not choice.isdigit():
        print("Lựa chọn không hợp lệ")
        continue

    choice = int(choice)

    match choice:
        case 1:
            display_students(students)

        case 2:
            add_student(students)

        case 3:
            update_score(students)

        case 4:
            evaluate_students(students)
        case 5:
            print("Cảm ơn bạn đã sử dụng hệ thống!")
            break
        case _:
            print("Lựa chọn không hợp lệ")
