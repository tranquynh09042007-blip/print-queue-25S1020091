GIA_TRANG = 400
TRANG_TOI_DA = 20
giay_con = 30

hang_doi = []  # mỗi lệnh in: {"ma_sv": ..., "so_trang": ...}, theo thứ tự gửi


def gui_lenh_in(ma_sv, so_trang):
    if so_trang < 1 or so_trang > TRANG_TOI_DA:
        return False

    for lenh in hang_doi:
        if lenh["ma_sv"] == ma_sv:
            return False

    hang_doi.append({"ma_sv": ma_sv, "so_trang": so_trang})
    return True


def xem_hang_doi():
    tong_trang = 0
    for stt, lenh in enumerate(hang_doi, start=1):
        print(f"{stt}. MSSV: {lenh['ma_sv']} - So trang: {lenh['so_trang']}")
        tong_trang += lenh["so_trang"]
    return tong_trang


def in_tiep():
    global giay_con
    if not hang_doi:
        return -1

    lenh_dau = hang_doi[0]
    so_trang = lenh_dau["so_trang"]
    if so_trang > giay_con:
        return -1

    print(f"Dang in - MSSV: {lenh_dau['ma_sv']} - So trang: {so_trang}")
    hang_doi.pop(0)
    giay_con -= so_trang
    return so_trang * GIA_TRANG


if __name__ == "__main__":
    print("Hàng đợi in phòng máy")