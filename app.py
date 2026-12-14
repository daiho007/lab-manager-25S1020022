def xem_dang_muon():
    for tb in thiet_bi:
        if tb["nguoi_muon"] is not None:
            print(tb["ma"], "-", tb["ten"],
                  "- Người mượn:", tb["nguoi_muon"],
                  "- Số ngày mượn:", tb["so_ngay"])