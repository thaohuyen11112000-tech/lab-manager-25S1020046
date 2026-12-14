MUC_PHAT = 7000

thiet_bi = [
    {"ma": "TB01", "ten": "Máy chiếu", "nguoi_muon": None, "so_ngay": 0},
    {"ma": "TB02", "ten": "Arduino Kit", "nguoi_muon": None, "so_ngay": 0},
    {"ma": "TB03", "ten": "Webcam", "nguoi_muon": None, "so_ngay": 0},
]

def muon_thiet_bi(ma_tb, ma_sv, so_ngay):
    if so_ngay <= 0:
        return False
    for tb in thiet_bi:
        if tb["ma"] == ma_tb:
            if tb["nguoi_muon"] is None:
                tb["nguoi_muon"] = ma_sv
                tb["so_ngay"] = so_ngay
                return True
            return False
    return False

def xem_dang_muon():
    pass


def tra_thiet_bi(ma_tb, so_ngay_giu):
    pass

if __name__ == "__main__":
    print("Quản lý thiết bị phòng Lab")
    print("1. Mượn TB01:", muon_thiet_bi("TB01", "25S1020046", 3))
    print("2. Mượn lại TB01 khi đang mượn:", muon_thiet_bi("TB01", "25S1020010", 2))