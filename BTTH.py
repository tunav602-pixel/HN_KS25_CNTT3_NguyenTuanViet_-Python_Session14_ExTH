grade_book = [
    {"id": "SV01", "name": "Nguyễn Văn A", "info": (8.5, 7.0)},
    {"id": "SV02", "name": "Trần Thị B", "info": (6.0, 9.0)}
]

def display_grades(book):
    grade_book = [
    {"id": "SV01", "name": "Nguyễn Văn A", "info": (8.5, 7.0)},
    {"id": "SV02", "name": "Trần Thị B", "info": (6.0, 9.0)}
]

def display_grades(book):
    print('--- BẢNG ĐIỂM HỌC SINH ---')
    print(f"{'STT':<5} | {'Mã SV':<10} | {'Họ và Tên':<20} | {'Toán':<8} | {'Anh':<8} | {'ĐTB'}")
    print("-" * 75) 
    
    for index, student in enumerate(book):
        math_score = student['info'][0]
        english_score = student['info'][1]
        avg_score = round(sum(student['info']) / len(student['info']), 2)
        
        print(f"{index + 1:<5} | {student['id']:<10} | {student['name']:<20} | {math_score:<8} | {english_score:<8} | {avg_score}")


def add_student(book):
    print('\n--- THÊM HỒ SƠ HỌC SINH MỚI ---')
    list_id = [student['id'] for student in book]
    
    while True:
        id_input = input("Nhập mã học sinh mới: ").strip().upper()
        if id_input in list_id:
            print(f"Lỗi: Mã học sinh {id_input} đã tồn tại! Vui lòng nhập mã khác.")
        elif id_input == "":
            print("Mã học sinh không được để trống!")
        else:
            break
            
    name_input = input("Nhập tên học sinh: ").strip()
    
    while True:
        try:
            math_score = float(input("Nhập điểm Toán: "))
            if 0 <= math_score <= 10:
                break
            print("Điểm số không hợp lệ! (Phải từ 0 đến 10)")
        except ValueError:
            print("Vui lòng nhập đúng kiểu dữ liệu số!")
            
    while True:
        try:
            english_score = float(input("Nhập điểm Anh: "))
            if 0 <= english_score <= 10:
                break
            print("Điểm số không hợp lệ! (Phải từ 0 đến 10)")
        except ValueError:
            print("Vui lòng nhập đúng kiểu dữ liệu số!")
            
    book.append({
        "id": id_input,
        "name": name_input,
        "info": (math_score, english_score)
    })
    print(f"Thành công: Đã thêm học sinh {id_input} vào hệ thống!")


def find_student_by_id(book, id_check):
    list_id = [student['id'] for student in book]
    if id_check in list_id:
        return list_id.index(id_check)
    return -1

def update_scores(book):
    print('\n--- CẬP NHẬT ĐIỂM SỐ ---')
    id_input = input("Nhập mã học sinh cần cập nhật: ").strip().upper()
    index = find_student_by_id(book, id_input)
    
    if index == -1:
        print(f"Lỗi: Không tìm thấy học sinh với mã {id_input}!")
        return
        
    print(f"Đang cập nhật điểm cho học sinh: {book[index]['name']}")
    
    while True:
        try:
            new_math = float(input("Nhập điểm Toán mới: "))
            if 0 <= new_math <= 10:
                break
            print("Điểm không hợp lệ!")
        except ValueError:
            print("Vui lòng nhập số!")
            
    while True:
        try:
            new_english = float(input("Nhập điểm Anh mới: "))
            if 0 <= new_english <= 10:
                break
            print("Điểm không hợp lệ!")
        except ValueError:
            print("Vui lòng nhập số!")
            
    book[index]['info'] = (new_math, new_english)
    print(f"Thành công: Đã cập nhật điểm cho học sinh {id_input}!")

def delete_student(book):
    print('\n--- XÓA HỒ SƠ HỌC SINH ---')
    id_input = input("Nhập mã học sinh cần xóa: ").strip().upper()
    index = find_student_by_id(book, id_input)
    
    if index == -1:
        print(f"Lỗi: Không tìm thấy học sinh với mã {id_input} để xóa!")
    else:
        deleted_student = book.pop(index)
        print(f"Thành công: Đã xóa hồ sơ học sinh {deleted_student['id']} khỏi hệ thống!")

while True:
    try:
        choice = int(input('''
=== HỆ THỐNG QUẢN LÝ ĐIỂM SỐ ===
1. Xem bảng điểm học sinh
2. Thêm hồ sơ học sinh mới
3. Cập nhật điểm số
4. Xóa hồ sơ học sinh
5. Thoát chương trình
================================
Chọn chức năng (1-5):
'''))
        if choice <= 0 or choice > 5:
            print("Menu không tồn tại!")

        match choice:
            case 1:
                display_grades(grade_book)
            
            case 2:
                add_student(grade_book)
            case 3:
                update_scores(grade_book)
            case 4:
                delete_student(grade_book)
            case 5:
                print("Cảm ơn bạn đã sử dụng hệ thống. Hẹn gặp lại!")
                break
            


                    

    except ValueError:
        print("Vui lòng nhập đúng kiểu dữ liệu!")