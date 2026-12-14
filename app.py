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
    dang_muon = [tb for tb in thiet_bi if tb["nguoi_muon"] is not None]
    if not dang_muon:
        print("Hiện không có thiết bị nào đang được mượn.")
        return 0
    for tb in dang_muon:
        print(
            f"{tb['ma']} - {tb['ten']} | Người mượn: {tb['nguoi_muon']} | Số ngày: {tb['so_ngay']}"
        )
    return len(dang_muon)

def tra_thiet_bi(ma_tb, so_ngay_giu):
    for tb in thiet_bi:
        if tb["ma"] == ma_tb:
            if tb["nguoi_muon"] is None:
                return -1
            ngay_tre = max(0, so_ngay_giu - tb["so_ngay"])
            tien_phat = ngay_tre * MUC_PHAT
            tb["nguoi_muon"] = None
            tb["so_ngay"] = 0
            return tien_phat
    return -1 

if __name__ == "__main__":
    print("Quản lý thiết bị phòng Lab")
    print("1. Mượn TB01:", muon_thiet_bi("TB01", "25S1020046", 3))
    print("2. Mượn lại TB01 khi đang mượn:", muon_thiet_bi("TB01", "25S1020010", 2))
    print("3. Số thiết bị đang mượn:", xem_dang_muon())
    print("4. Trả TB01 (giữ 5 ngày - trễ 2 ngày):", tra_thiet_bi("TB01", 5))
    print("5. Trả TB01 khi chưa mượn:", tra_thiet_bi("TB01", 2))
    print("6. Trả mã không tồn tại TB99:", tra_thiet_bi("TB99", 2))
    print("7. Mượn lại TB01 sau khi trả:", muon_thiet_bi("TB01", "25S1020046", 2))