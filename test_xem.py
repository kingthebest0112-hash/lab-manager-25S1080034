from app import thiet_bi, muon_thiet_bi, xem_dang_muon

# Dat lai trang thai ban dau
for tb in thiet_bi:
    tb["nguoi_muon"] = None
    tb["so_ngay"] = 0

# Cho sinh vien muon TB01
muon_thiet_bi("TB01", "25S1080034", 3)

# Lay danh sach thiet bi dang duoc muon
ket_qua = xem_dang_muon()

# Kiem tra so luong thiet bi dang duoc muon
assert len(ket_qua) == 1

# Kiem tra dung ma thiet bi
assert ket_qua[0]["ma"] == "TB01"

# Kiem tra dung nguoi muon
assert ket_qua[0]["nguoi_muon"] == "25S1080034"

print("Tat ca kiem thu xem thiet bi dang muon deu thanh cong!")