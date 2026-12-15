# MUC_PHAT=1000*(4+1)=5000   số cuối msv là 4

# Tien phat cho moi ngay tre
MUC_PHAT = 5000

# Danh sach thiet bi
thiet_bi = [
    {"ma": "TB01", "ten": "May chieu", "nguoi_muon": None, "so_ngay": 0},
    {"ma": "TB02", "ten": "Arduino Kit", "nguoi_muon": None, "so_ngay": 0},
    {"ma": "TB03", "ten": "Webcam", "nguoi_muon": None, "so_ngay": 0},
]



# 1. Ham muon thiet bi
def muon_thiet_bi(ma_tb, ma_sv, so_ngay):

    # Duyet tung thiet bi trong danh sach
    for tb in thiet_bi:

        # Kiem tra ma thiet bi co trung khong
        if tb["ma"] == ma_tb:

            # Kiem tra thiet bi da co nguoi muon chua
            if tb["nguoi_muon"] is not None:
                return False

            # Luu ma sinh vien muon thiet bi
            tb["nguoi_muon"] = ma_sv

            # Luu so ngay muon
            tb["so_ngay"] = so_ngay

            # Muon thanh cong
            return True

    # Khong tim thay ma thiet bi
    return False


# 2. Ham xem dang muon
def xem_dang_muon():

    # Tao danh sach chua cac thiet bi dang duoc muon
    danh_sach = []

    # Duyet qua tung thiet bi
    for tb in thiet_bi:

        # Kiem tra thiet bi co nguoi muon hay khong
        if tb["nguoi_muon"] is not None:

            # Them thiet bi vao danh sach
            danh_sach.append(tb)

    # Tra ve danh sach thiet bi dang duoc muon
    return danh_sach

# 3. Ham tra thiet bi
def tra_thiet_bi(ma_tb, so_ngay_giu):

    # Duyet tung thiet bi trong danh sach
    for tb in thiet_bi:

        # Kiem tra ma thiet bi
        if tb["ma"] == ma_tb:

            # Kiem tra thiet bi co dang duoc muon khong
            if tb["nguoi_muon"] is None:
                return False

            # Tinh so ngay tre han (gia su thoi han la 7 ngay)
            so_ngay_tre = max(0, so_ngay_giu - 7)

            # Tinh tien phat
            tien_phat = so_ngay_tre * MUC_PHAT

            # Cap nhat trang thai thiet bi
            tb["nguoi_muon"] = None
            tb["so_ngay"] = 0

            # Tra ve tien phat
            return tien_phat

    # Khong tim thay thiet bi
    return False


if __name__ == "__main__":
    print("Quan ly thiet bi phong Lab")

