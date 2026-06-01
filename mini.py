# khởi tạo dữ liệu
parking_lot = []
next_id = 1

while True:
    print("===========================")
    print("\n QUẢN LÝ BÃI XE - SMART PARKING: ")
    print("1. thêm xe mới vào bãi")
    print("2. hiển thị danh sách xe trong bãi")
    print("3. tìm kiếm xe theo mã (id)")
    print("4. xóa xe khỏi bãi (khi xe ra)")
    print("5. thoát chương trình")
    
    choice = input("nhập lựa chọn của bạn :")
    
    # chức năng 1 thêm xe mới:
    if choice == "1":
        print("\n[thêm xe]")
        # kiểm tra không được để trống loại xe
        vehicle_type = input("nhập loại xe").strip()
        while vehicle_type == "":
            vehicle_type = input("không được để trống ! yêu cầu người dùng nhập lại").strip()
        # kiểm tra không được để trống tên chủ xe
        owner = input("nhập tên chủ xe").strip()
        while owner == "":
            owner = input("không được để trống ! yêu cầu nhập lại tên chủ xe").strip()
        
        # lưu vào dictionary và thêm vào list
        new_vehicle = {"id" : next_id, "type": vehicle_type, "owner": owner,}
        parking_lot.append(new_vehicle) 
        print(f"thành công ! mã id của xe là : {next_id}")   
        next_id += 1
    
# chức năng 2 hiển thị danh sách
    elif choice == "2":
        print("\n[danh sách xe trong bãi]")
        if len(parking_lot) == 0:
            print("bãi xe đang trống!")
        else: 
            # in tiêu đề bảng
            print("id  / loại xe / chủ xe")
            print("-" *35)
            # duyệt danh sách in từng xe 
            for vehicle in parking_lot:
                print(f"{vehicle['id']}  / {vehicle['type']} / {vehicle['owner']}")
    
    # chức năng 3 tìm kiếm theo id 
    elif choice == "3":
        print("\n[tìm kiếm xe theo mã id]")
        search_id = input("nhập mã id cần tìm: ")
        
        