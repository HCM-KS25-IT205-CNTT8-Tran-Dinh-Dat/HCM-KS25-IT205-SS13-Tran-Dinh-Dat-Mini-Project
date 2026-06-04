parking_lot = []

next_id = 1

while True:
    print("---------------------------------------")
    print(" QUẢN LÝ BÃI XE - SMART PARKING")
    print("---------------------------------------")
    print("1. Check-in (Đăng ký xe vào)")
    print("2. Báo cáo tồn kho (Hiển thị danh sách)")
    print("3. Tìm kiếm xe (Theo biển số)")
    print("4. Check-out (Xử lý xe ra & Tính phí)")
    print("5. Thoát chương trình")
    print("--------------------------------------" )

    try:
        choice = int(input("Nhập lựa chọn của bạn (1-5): "))
    except ValueError:
        print(" Lựa chọn không hợp lệ. Vui lòng nhập từ 1-5!")
        continue

    # ==================================================
    # CHECK-IN
    # ==================================================
    if choice == 1:
        plate = input("Nhập biển số xe: ").strip()

        if plate == "":
            print("[Lỗi]: Biển số không được để trống!")
            continue

        duplicate = False

        for vehicle in parking_lot:
            if vehicle["plate"].upper() == plate.upper():
                duplicate = True
                break

        if duplicate:
            print("[Lỗi]: Xe với biển số này đã tồn tại trong bãi!")
            continue

        while True:
            try:
                vehicle_type = int(
                    input("Nhập loại xe (1: Xe máy, 2: Ô tô): ")
                )

                if vehicle_type not in [1, 2]:
                    print(
                        "[Lỗi]: Loại xe không hợp lệ (1: Xe máy, 2: Ô tô)!"
                    )
                    continue

                break

            except ValueError:
                print(
                    "[Lỗi]: Loại xe không hợp lệ (1: Xe máy, 2: Ô tô)!"
                )

        while True:
            try:
                entry_time = int(input("Nhập giờ vào: "))

                if entry_time < 0 or entry_time > 24:
                    print("[Lỗi]: Giờ vào phải từ 0 đến 24!")
                    continue

                break

            except ValueError:
                print("[Lỗi]: Giờ vào không hợp lệ!")

        vehicle = {
            "id": next_id,
            "plate": plate.upper(),
            "type": vehicle_type,
            "entry_time": entry_time
        }

        parking_lot.append(vehicle)

        print(
            f"[Thành công]: Xe {plate.upper()} đã được đăng ký vào bãi."
        )

        next_id += 1

    # ==================================================
    # BÁO CÁO TỒN KHO
    # ==================================================
    elif choice == 2:

        if len(parking_lot) == 0:
            print("\n[Thông báo: Bãi xe hiện đang trống!]")
            continue

        print()
        print(
            f"{'ID':<5}| {'Biển số xe':<15}| {'Loại xe':<10}| {'Giờ vào':<8}"
        )
        print("-" * 50)

        for vehicle in parking_lot:

            vehicle_name = (
                "Xe máy"
                if vehicle["type"] == 1
                else "Ô tô"
            )

            print(
                f"{vehicle['id']:<5}| "
                f"{vehicle['plate']:<15}| "
                f"{vehicle_name:<10}| "
                f"{vehicle['entry_time']:<8}"
            )

    # ==================================================
    # TÌM KIẾM XE
    # ==================================================
    elif choice == 3:

        plate = input("Nhập biển số xe cần tìm: ").strip()

        if plate == "":
            print("[Lỗi]: Biển số không được để trống!")
            continue

        found = False

        for vehicle in parking_lot:

            if vehicle["plate"].upper() == plate.upper():
                print("Thông tin chi tiết:", vehicle)
                found = True
                break

        if not found:
            print(
                f"[Lỗi]: Không tìm thấy biển số "
                f"{plate.upper()} trong hệ thống!"
            )

    # ==================================================
    # CHECK-OUT
    # ==================================================
    elif choice == 4:

        plate = input("Nhập biển số xe cần ra: ").strip()

        if plate == "":
            print("[Lỗi]: Biển số không được để trống!")
            continue

        found_vehicle = None

        for vehicle in parking_lot:

            if vehicle["plate"].upper() == plate.upper():
                found_vehicle = vehicle
                break

        if found_vehicle is None:
            print(
                f"[Lỗi]: Không tìm thấy biển số "
                f"{plate.upper()} trong hệ thống!"
            )
            continue

        while True:
            try:
                exit_time = int(input("Nhập giờ ra: "))

                if exit_time < found_vehicle["entry_time"]:
                    print(
                        "[Lỗi]: Giờ ra phải sau hoặc bằng giờ vào!"
                    )
                    continue

                break

            except ValueError:
                print("[Lỗi]: Giờ ra không hợp lệ!")

        parking_hours = (
            exit_time - found_vehicle["entry_time"]
        )

        # Đơn giá
        if found_vehicle["type"] == 1:
            unit_price = 5000      # Xe máy
        else:
            unit_price = 10000     # Ô tô

        total_fee = parking_hours * unit_price

        print(f"Tổng phí phải trả: {total_fee} VNĐ")

        parking_lot.remove(found_vehicle)

        print(
            f"[Thành công]: Đã xóa xe ID "
            f"{found_vehicle['id']} thành công!"
        )

    # ==================================================
    # THOÁT
    # ==================================================
    elif choice == 5:
        print("Đã thoát chương trình.")
        break

   
    else:
        print("[Lỗi]: Lựa chọn không hợp lệ. Vui lòng nhập từ 1-5!")