raw_batch = " LAP-VN-23-001 ; mou-us-24-012 ; KEY-vn-23-abc ; lap-JP-22-045 ; MOn-vn-24-099 "

while True:
    print("\n===== HỆ THỐNG GIẢI MÃ DỮ LIỆU KHO HÀNG =====")
    print("1. Hiển thị chuỗi mã vạch gốc")
    print("2. Giải mã, làm sạch và in báo cáo kiểm kê")
    print("3. Tra cứu nhanh theo đuôi Serial")
    print("4. Thoát chương trình")
    
    user_choice = input("Nhập lựa chọn của bạn (1-4): ")
    if user_choice == "1":
        print("\n--- DỮ LIỆU MÃ VẠCH GỐC TỪ MÁY QUÉT ---")
        print(raw_batch)

    elif user_choice == "2":
        raw_items = raw_batch.split(';')
        
        total_items = len(raw_items)
        valid_count = 0
        
        print("\n================================== BÁO CÁO KIỂM KÊ KHO HÀNG ==================================")
        
        print(f"{'MÃ SP':<20} | {'XUẤT XỨ':<12} | {'NĂM SX':<10} | {'SERIAL':<10} | {'TRẠNG THÁI'}")
        print("-" * 94)
        
        for item in raw_items:
            clean_item = item.strip().upper()
            
            parts = clean_item.split('-')
            
            product_type = parts[0]
            country = parts[1]
            year = parts[2]
            serial = parts[3]
            
            full_year = f"20{year}"
            
            if serial.isdigit():
                status = "Pass"
                valid_count += 1
            else:
                status = "Lỗi Serial - Reject"
            print(f"{clean_item:<20} | {country:<12} | {full_year:<10} | {serial:<10} | {status}")
            
        print("-" * 94)
        print(f"Tổng kết: Đã giải mã thành công {valid_count} sản phẩm hợp lệ / Tổng số {total_items} sản phẩm.")

    elif user_choice == "3":
       
        search_input = input("Nhập 2 số cuối của Serial cần tìm: ")
        
        clean_search = search_input.strip()
        
        is_found = False
        
        raw_items = raw_batch.split(';')
        
        print(f"\n--- KẾT QUẢ TÌM KIẾM CHO ĐUÔI SERIAL '{clean_search}' ---")
        
        for item in raw_items:
            clean_item = item.strip().upper()
            parts = clean_item.split('-')
            serial = parts[3]
            
            serial_tail = serial[-2:]
            
            if serial_tail == clean_search:
               
                country = parts[1]
                full_year = f"20{parts[2]}"
                
                print(f"Tìm thấy sản phẩm: {clean_item}")
                print(f" -> Xuất xứ: {country} | Năm sản xuất: {full_year} | Số Serial: {serial}")
                is_found = True
                
        if not is_found:
            print("Không tìm thấy sản phẩm phù hợp.")
    elif user_choice == "4":
        print("\nĐóng ca kiểm kho. Chào tạm biệt!")
        break  
    else:
        print("\nChức năng không tồn tại, vui lòng nhập số từ 1-4!")