from app import thiet_bi, muon_thiet_bi, tra_thiet_bi

# Dat lai trang thai ban dau
for tb in thiet_bi:
    tb["nguoi_muon"] = None
    tb["so_ngay"] = 0

# Muon TB01
muon_thiet_bi("TB01", "25S1080034", 3)

# Tra dung han (5 ngay)
ket_qua = tra_thiet_bi("TB01", 5)
assert ket_qua == 0
assert thiet_bi[0]["nguoi_muon"] is None

# Muon lai TB01
muon_thiet_bi("TB01", "25S1080034", 3)

# Tra tre 2 ngay (9 ngay)
ket_qua = tra_thiet_bi("TB01", 9)
assert ket_qua == 10000
assert thiet_bi[0]["nguoi_muon"] is None

# Tra thiet bi khong ton tai
ket_qua = tra_thiet_bi("TB99", 5)
assert ket_qua == False

print("Tat ca kiem thu tra thiet bi deu thanh cong!")