from datetime import datetime

def evaluate_flex_time(attendance_book):
    """Đánh giá vi phạm dựa trên luật Flex-time."""
    print("\n--- KẾT QUẢ ĐÁNH GIÁ VI PHẠM ---")
    
    fmt = "%H:%M"
    limit_time = datetime.strptime("10:00", fmt)
    
    for emp in attendance_book:
        clock_in_str, clock_out_str = emp["times"]
        
        # Nếu chưa chấm công ra, bỏ qua không đánh giá vi phạm cuối ngày
        if clock_out_str is None:
            print(f"{emp['id']} - {emp['name']}: [Đang làm việc] Chưa đủ dữ liệu đánh giá.")
            continue
            
        # Chuyển đổi chuỗi sang đối tượng datetime để tính toán
        time_in = datetime.strptime(clock_in_str, fmt)
        time_out = datetime.strptime(clock_out_str, fmt)
        
        # 1. Kiểm tra đi muộn quá quy định (sau 10:00)
        if time_in > limit_time:
            print(f" {emp['id']} - Vi phạm: Đến muộn quá 90 phút (Vào lúc {clock_in_str}).")
        else:
            # 2. Tính tổng thời gian làm việc (tính bằng giây rồi đổi ra giờ)
            duration = time_out - time_in
            hours_worked = duration.total_seconds() / 3600
            
            if hours_worked < 9.0:
                print(f" {emp['id']} - Vi phạm: Về sớm, chưa hoàn thành đủ 9 tiếng bù giờ (Làm được {hours_worked:.1f}h).")
            else:
                print(f" {emp['id']} - Hợp lệ: Hoàn thành ca làm việc ({hours_worked:.1f}h).")
