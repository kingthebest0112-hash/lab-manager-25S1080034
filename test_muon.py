
# Import danh sach thiet bi va ham muon tu app.py
from app import thiet_bi, muon_thiet_bi

# Dua danh sach thiet bi ve trang thai ban dau
for tb in thiet_bi:
    tb["nguoi_muon"] = None
    tb["so_ngay"] = 0

# TEST 1: Muon thiet bi thanh cong
ket_qua = muon_thiet_bi("TB01", "25S1080034", 3)
assert ket_qua == True

# Kiem tra thong tin nguoi muon
assert thiet_bi[0]["nguoi_muon"] == "25S1080034"
assert thiet_bi[0]["so_ngay"] == 3

# TEST 2: Khong cho muon thiet bi da co nguoi muon
ket_qua = muon_thiet_bi("TB01", "25S1080035", 2)
assert ket_qua == False

# TEST 3: Ma thiet bi khong ton tai
ket_qua = muon_thiet_bi("TB99", "25S1080034", 2)
assert ket_qua == False

print("Tat ca kiem thu muon thiet bi deu thanh cong!")
