# Import nâng cao sử dụng alias tránh xung đột namespace
from hrm_package.ui_display import display_records as show_table
from hrm_package.attendance_logic import clock_in as check_in, clock_out as check_out
from hrm_package.time_calc import evaluate_flex_time as evaluate

def main():
    # Khởi tạo Mock Data dữ liệu mẫu ban đầu
    attendance_book = [
        {"id": "NV01", "name": "Nguyễn Văn A", "times": ("08:30", "17:30")},
        {"id": "NV02", "name": "Trần Thị B", "times": ("09:30", None)}, 
        {"id": "NV03", "name": "Lê Văn C", "times": ("10:15", "19:15")}
    ]
    
    while True:
        print("\n=== HỆ THỐNG CHẤM CÔNG RIKKEI (FLEX-TIME) ===")
        print("1. Xem bảng chấm công ngày")
        print("2. Chấm công Vào (Clock-in)")
        print("3. Chấm công Ra (Clock-out)")
        print("4. Đánh giá vi phạm")
        print("5. Thoát chương trình")
        print("=================================================")
        
        choice = input("Chọn chức năng (1-5): ").strip()
        
        if choice == "1":
            show_table(attendance_book)
        elif choice == "2":
            check_in(attendance_book)
        elif choice == "3":
            check_out(attendance_book)
        elif choice == "4":
            evaluate(attendance_book)
        elif choice == "5":
            print(" Đã thoát hệ thống. Tạm biệt!")
            break
        else:
            print(" Lựa chọn không hợp lệ! Vui lòng chọn từ 1 đến 5.")

if __name__ == "__main__":
    main()
