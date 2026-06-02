grade_book = [
    {"id": "SV01", "name": "Nguyễn Văn A", "info": (8.5, 7.0)},
    {"id": "SV02", "name": "Trần Thị B", "info": (6.0, 9.0)}
]

def display_grades(book):
    if len(book) == 0:
        print("Danh sách học viên hiện đang trống.")
        return
        
    print("\n--- BẢNG ĐIỂM HỌC SINH ---")
    print("Mã SV | Tên Học Sinh        | Điểm Toán | Điểm Anh | ĐTB")
    print("-----------------------------------------------------------------------")
    for index, value in enumerate(book):
        math_score = value["info"][0]
        english_score = value["info"][1]
        average_score = (math_score + english_score) / 2
        print(f"{value['id']:<5} | {value['name']:<19} | {math_score:<9} | {english_score:<8} | {average_score}")
    print("-----------------------------------------------------------------------")

def add_student(book):
    while True:
        student_id = input("Nhập mã học sinh mới: ").strip()
        
        is_duplicate = False
        for index, value in enumerate(book):
            if value["id"] == student_id:
                is_duplicate = True
                break
                
        if is_duplicate == True:
            print(f"Lỗi: Mã học sinh {student_id} đã tồn tại! Vui lòng nhập mã khác.")
            continue
        break
        
    name = input("Nhập tên học sinh: ").strip()
    math_score = float(input("Nhập điểm Toán: "))
    english_score = float(input("Nhập điểm Anh: "))
    
    new_student = {
        "id": student_id,
        "name": name,
        "info": (math_score, english_score)
    }
    book.append(new_student)
    print(f"Thành công: Đã thêm học sinh {student_id} vào hệ thống!")

def update_scores(book):
    student_id = input("Nhập mã học sinh cần cập nhật: ").strip()
    
    is_found = False
    for index, value in enumerate(book):
        if value["id"] == student_id:
            math_score = float(input("Nhập điểm Toán mới: "))
            english_score = float(input("Nhập điểm Anh mới: "))
            value["info"] = (math_score, english_score)
            print(f"Thành công: Đã cập nhật điểm cho học sinh {student_id}!")
            is_found = True
            break
            
    if is_found == False:
        print("Lỗi: Không tìm thấy mã học sinh!")

def delete_student(book):
    student_id = input("Nhập mã học sinh cần xóa: ").strip()
    
    remove_index = -1
    for index, value in enumerate(book):
        if value["id"] == student_id:
            remove_index = index
            break
            
    if remove_index != -1:
        book.pop(remove_index)
        print(f"Thành công: Đã xóa hồ sơ học sinh {student_id} khỏi hệ thống!")
    else:
        print("Lỗi: Không tìm thấy mã học sinh để xóa!")

def main():
    while True:
        print("\n=== HỆ THỐNG QUẢN LÝ ĐIỂM SỐ ===")
        print("1. Xem bảng điểm học sinh")
        print("2. Thêm hồ sơ học sinh mới")
        print("3. Cập nhật điểm số")
        print("4. Xóa hồ sơ học sinh")
        print("5. Thoát chương trình")
        print("================================")
        
        choice = input("Chọn chức năng (1-5): ").strip()
        
        match choice:
            case "1":
                display_grades(grade_book)
            case "2":
                add_student(grade_book)
            case "3":
                update_scores(grade_book)
            case "4":
                delete_student(grade_book)
            case "5":
                print("Cảm ơn bạn đã sử dụng hệ thống. Hẹn gặp lại!")
                break
            case _:
                print("Lựa chọn không hợp lệ! Vui lòng chọn từ 1 đến 5.")

main()