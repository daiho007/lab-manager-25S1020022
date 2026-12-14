def xem_dang_muon():
    so_luong = 0

    for tb in thiet_bi:
        if tb["nguoi_muon"] is not None:
            print(tb["ma"], "-", tb["ten"],
                  "- Người mượn:", tb["nguoi_muon"],
                  "- Số ngày mượn:", tb["so_ngay"])
            so_luong += 1

    return so_luong