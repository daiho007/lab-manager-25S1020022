<<<<<<< HEAD

=======
MUC_PHAT = 3000
thiet_bi = [
{"ma": "TB01", "ten": "Máy chiếu", "nguoi_muon": None, "so_ngay": 0},
{"ma": "TB02", "ten": "Arduino Kit", "nguoi_muon": None, "so_ngay": 0},
{"ma": "TB03", "ten": "Webcam", "nguoi_muon": None, "so_ngay": 0},
]
>>>>>>> 63b56b1 (cập nhật mã nguồn)
def muon_thiet_bi(ma_tb, ma_sv, so_ngay):
    for tb in thiet_bi:
        if tb["ma"] == ma_tb:
            tb["nguoi_muon"] = ma_sv
            tb["so_ngay"] = so_ngay
            return True

    return False

def tra_thiet_bi(ma_tb, so_ngay_giu):
    for tb in thiet_bi:
        if tb["ma"] == ma_tb:
            if tb["nguoi_muon"] is None:
                return -1

            so_ngay_tre = so_ngay_giu - tb["so_ngay"]
            tien_phat = 0

            if so_ngay_tre > 0:
                tien_phat = so_ngay_tre * MUC_PHAT

            tb["nguoi_muon"] = None
            tb["so_ngay"] = 0
            return tien_phat

    return -1

def xem_dang_muon():
    so_luong = 0
    for tb in thiet_bi:
        if tb["nguoi_muon"] is not None:
            print(tb["ma"], "-", tb["ten"],
                  "- Người mượn:", tb["nguoi_muon"],
                  "- Số ngày mượn:", tb["so_ngay"])
            so_luong += 1

    return so_luong


