raw_logs = []
processed_logs = []

def clean_logs(log_data):
    table = str.maketrans("", "", "!@#$")
    cleaned = log_data.translate(table)
    logs = [log.strip() for log in cleaned.split(";") if log.strip()]
    return logs

def filter_logs():
    global processed_logs

    if len(raw_logs) == 0:
        print("Chưa có dữ liệu log, vui lòng thực hiện chức năng 1")
        return

    processed_logs = [log for log in raw_logs if "ERROR" in log.upper() or "CRITICAL" in log.upper()]

    print("--- LỌC CẢNH BÁO ---")

    if len(processed_logs) > 0:
        print(f"Tìm thấy {len(processed_logs)} cảnh báo nguy hiểm:")
        for log in processed_logs:
            print("-", log)
    else:
        print("Không tìm thấy cảnh báo nguy hiểm nào.")

def mask_ip():
    if len(raw_logs) == 0:
        print("Chưa có dữ liệu log, vui lòng thực hiện chức năng 1")
        return

    print("--- MÃ HÓA IP ---")

    masked_logs = []

    for log in processed_logs:
        words = log.split()

        for i in range(len(words)):
            if "." in words[i]:
                parts = words[i].split(".")
                if len(parts) == 4:
                    words[i] = ".".join(parts[:2]) + ".*.*"

        masked_logs.append(" ".join(words))

    if len(masked_logs) > 0:
        print("Báo cáo log an toàn:")
        for i in range(len(masked_logs)):
            print(f"{i + 1}. {masked_logs[i]}")
    else:
        print("Không có log nguy hiểm để mã hóa.")

while True:
    print("\n============= SECURITY LOG ANALYZER =============")
    print("1. Nhập và làm sạch dữ liệu Log thô")
    print("2. Lọc các Log cảnh báo mức độ cao (ERROR/CRITICAL)")
    print("3. Mã hóa địa chỉ IP (Masking)")
    print("4. Đóng hệ thống")
    print("=================================================")

    choice = input("Chọn chức năng (1-4): ")

    if choice == "1":
        print("--- NẠP DỮ LIỆU LOG ---")
        log_input = input("Nhập chuỗi log thô (cách nhau bởi dấu ;): ")
        raw_logs = clean_logs(log_input)
        print(f"Đã làm sạch và lưu {len(raw_logs)} dòng log vào hệ thống.")

    elif choice == "2":
        filter_logs()

    elif choice == "3":
        mask_ip()

    elif choice == "4":
        print("Đóng hệ thống thành công!")
        break

    else:
        print("Lựa chọn không hợp lệ!")