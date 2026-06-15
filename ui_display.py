from tabulate import tabulate

def display_records(attendance_book):
    """Hiển thị danh sách chấm công dưới dạng bảng đẹp mắt."""
    print("\n--- BẢNG CHẤM CÔNG ---")
    
    # Chuẩn bị dữ liệu để đưa vào tabulate
    table_data = []
    for emp in attendance_book:
        clock_in = emp["times"][0]
        clock_out = emp["times"][1] if emp["times"][1] is not None else "[Đang làm việc]"
        
        table_data.append([emp["id"], emp["name"], clock_in, clock_out])
    
    # Định nghĩa tiêu đề cột
    headers = ["Mã NV", "Tên Nhân Viên", "Giờ Vào", "Giờ Ra"]
    
    # In bảng bằng tabulate với định dạng cấu trúc rõ ràng
    print(tabulate(table_data, headers=headers, tablefmt="grid"))
