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