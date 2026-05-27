"""
Tạo playlist rỗng
Lặp vô hạn:
    Hiển thị menu chính
    Nhập lựa chọn
    Nếu chọn 1:
        Hiển thị menu thêm bài hát
        Nhập tên bài hát
        Nếu chọn thêm cuối:
            append()
        Nếu chọn chèn vị trí:
            nhập index
            kiểm tra index hợp lệ
            insert()
    Nếu chọn 2:
        Nếu playlist rỗng:
            báo lỗi
        Ngược lại:
            hiển thị danh sách bài hát
    Nếu chọn 3:
        Nếu playlist rỗng:
            báo lỗi
        Ngược lại:
            hiển thị menu xóa
            xóa theo tên hoặc vị trí
    Nếu chọn 4:
        Nếu playlist rỗng:
            báo lỗi
        Ngược lại:
            hiển thị menu sắp xếp/trích xuất
            sort() hoặc slicing
    Nếu chọn 5:
        Thoát chương trình
    Ngược lại:
        Báo lỗi lựa chọn không hợp lệ
"""
playlist = []
while True:
    print("\n====== PLAYLIST MANAGEMENT ======")
    print("1. Them bai hat")
    print("2. Xem danh sach phat")
    print("3. Xoa bai hat")
    print("4. Sap xep va Trich xuat")
    print("5. Thoat")
    choice = input("Nhap lua chon: ")
    if choice == "1":
        print("\n1. Them vao cuoi danh sach")
        print("2. Chen vao vi tri bat ky")
        sub_choice = input("Nhap lua chon: ")
        if sub_choice == "1":
            song_name = input("Nhap ten bai hat: ")
            playlist.append(song_name)
            print("Them bai hat thanh cong!")
            print("So bai hat hien tai:", len(playlist))
        elif sub_choice == "2":
            song_name = input("Nhap ten bai hat: ")
            index = input("Nhap vi tri can chen: ")
            if index.isdigit():
                index = int(index)
                if index < 0 or index > len(playlist):
                    print("Vi tri khong hop le.")
                else:
                    playlist.insert(index, song_name)
                    print("Chen bai hat thanh cong!")
                    print("So bai hat hien tai:", len(playlist))
            else:
                print("Lua chon khong hop le, vui long nhap so nguyen")
        else:
            print("Lua chon khong hop le!")
    elif choice == "2":
        if len(playlist) == 0:
            print("Danh sach phat hien dang trong!")
        else:
            print("\n===== DANH SACH PHAT =====")
            for i in range(len(playlist)):
                print(i + 1, ".", playlist[i])
    elif choice == "3":
        if len(playlist) == 0:
            print("Danh sach phat hien dang trong!")
        else:
            print("\n1. Xoa theo ten bai hat")
            print("2. Xoa theo vi tri")
            sub_choice = input("Nhap lua chon: ")
            if sub_choice == "1":
                song_name = input("Nhap ten bai hat can xoa: ")
                if song_name in playlist:
                    playlist.remove(song_name)
                    print("Da xoa bai hat", song_name)
                else:
                    print("Khong tim thay bai hat trong danh sach phat.")
            elif sub_choice == "2":
                index = input("Nhap vi tri can xoa: ")
                if index.isdigit():
                    index = int(index)
                    if index < 0 or index >= len(playlist):
                        print("Vi tri khong hop le.")
                    else:
                        removed_song = playlist.pop(index)
                        print("Da xoa bai hat", removed_song)
                else:
                    print("Lua chon khong hop le, vui long nhap so nguyen")
            else:
                print("Lua chon khong hop le!")
    elif choice == "4":
        if len(playlist) == 0:
            print("Danh sach phat hien dang trong!")
        else:
            print("\n1. Sap xep theo alphabet")
            print("2. Nghe thu 3 bai hat dau tien")
            sub_choice = input("Nhap lua chon: ")
            if sub_choice == "1":
                playlist.sort()
                print("Danh sach sau khi sap xep:")
                for song in playlist:
                    print(song)
            elif sub_choice == "2":
                print("3 bai hat dau tien:")
                first_three = playlist[:3]
                for song in first_three:
                    print(song)
            else:
                print("Lua chon khong hop le!")
    elif choice == "5":
        print("Cam on ban da su dung dich vu. Tam biet!")
        break
    else:
        print("Lua chon khong hop le, vui long nhap so nguyen")