while True:
    print("\n===== MENU =====")
    print("1. Nhập dữ liệu và xem báo cáo thống kê")
    print("2. Xem hướng dẫn sử dụng")
    print("3. Thoát chương trình")
    
    choice = int(input("Mời bạn chọn chức năng (1-3): "))
    
    if choice == 1:
        branch_count = int(input("Nhập số lượng chi nhánh: "))
        class_count = int(input("Nhập số lớp học của từng chi nhánh: "))
        
        max_students = -1
        max_branch_name = ""
        low_class_count = 0  

        for branch_index in range(1, branch_count + 1):
            print(f"\n--- Chi nhánh {branch_index} ---")
            branch_total = 0  
            
            for class_index in range(1, class_count + 1):
                while True:
                    student_count = int(input(f"Nhập số học viên của lớp {class_index}: "))
                    if student_count < 0:
                        print("Số học viên không hợp lệ. Vui lòng nhập lại.")
                    else:
                        break  
                
                branch_total += student_count

                if student_count < 10:
                    print(f"-> Cảnh báo: Lớp {class_index} của Chi nhánh {branch_index} chỉ có {student_count} học viên (dưới 10).")
                    low_class_count += 1

            print(f"=> Tổng số học viên của Chi nhánh {branch_index}: {branch_total} học viên")
            
            if branch_total > max_students:
                max_students = branch_total
                max_branch_name = f"Chi nhánh {branch_index}"

        print("\n====== BÁO CÁO THỐNG KÊ ======")
        print(f"1. Chi nhánh có tổng số học viên cao nhất: {max_branch_name} ({max_students} học viên)")
        if low_class_count == 0:
            print("2. Không có lớp nào dưới 10 học viên.")
        else:
            print(f"2. Tổng số lớp có sĩ số thấp (dưới 10 học viên): {low_class_count} lớp.")
    
    elif choice == 2:
        print("\n--- HƯỚNG DẪN SỬ DỤNG ---")
        print("* Chức năng 1: Nhập số liệu chi nhánh và lớp học, hệ thống sẽ thống kê.")
        print("* Chức năng 2: Xem hướng dẫn sử dụng.")
        print("* Chức năng 3: Thoát chương trình.")
    
    elif choice == 3:
        print("\nThoát chương trình thành công. Hẹn gặp lại!")
        break  
    else:
        print("\nLựa chọn không hợp lệ! Vui lòng nhập số từ 1 đến 3.")
