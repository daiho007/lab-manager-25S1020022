def muon_thiet_bi(ma_tb, ma_sv, so_ngay):
    for tb in thiet_bi:
        if tb["ma"] == ma_tb:
            tb["nguoi_muon"] = ma_sv
            tb["so_ngay"] = so_ngay
            return True

    return False