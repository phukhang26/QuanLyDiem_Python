
import csv
import math
from pathlib import Path

## 0. Xac dinh du an
THU_MUC_DU_AN = Path(__file__).resolve().parent.parent
DUONG_DAN_CSV = THU_MUC_DU_AN / "data" / "sinhvien.csv"
DUONG_DAN_BAO_CAO = THU_MUC_DU_AN / "result" / "baocao.txt"


## 1. Doc du lieu  file CSV
def doc_du_lieu(duong_dan):
    danh_sach = []

    try:
        with open(duong_dan, "r", encoding="utf-8-sig", newline="") as file:
            reader = csv.DictReader(file)

            cot_can_co = [
                "ma_sv", "ho_ten", "diem_python", "diem_cSDL"
            ]

            if not reader.fieldnames or not all(
                cot in reader.fieldnames for cot in cot_can_co
            ):
                print("Loi: Tieu de file CSV khong dung!")
                return None

            for so_dong, dong in enumerate(reader, start=2):
                try:
                    ma_sv = dong["ma_sv"].strip()
                    ho_ten = dong["ho_ten"].strip()
                    diem_python = float(dong["diem_python"])
                    diem_csdl = float(dong["diem_cSDL"])

                    if not ma_sv or not ho_ten:
                        raise ValueError("Thieu ma sinh vien hoac ho ten")

                    if not math.isfinite(diem_python) or not math.isfinite(diem_csdl):
                        raise ValueError("Diem khong hop le")

                    if not (0 <= diem_python <= 10):
                        raise ValueError("Diem Python phai tu  0 den 10")

                    if not (0 <= diem_csdl <= 10):
                        raise ValueError("Diem CSDL phai tu 0 den 10")

                    sinh_vien = {
                        "ma_sv": ma_sv,
                        "ho_ten": ho_ten,
                        "diem_python": diem_python,
                        "diem_cSDL": diem_csdl
                    }

                    danh_sach.append(sinh_vien)

                except (ValueError, TypeError, KeyError, AttributeError) as e:
                    print(f"Loi du lieu dong {so_dong}: {e}")

        return danh_sach

    except FileNotFoundError:
        print("Loi: khong tim thay file sinhvien.csv!")
        return None

    except OSError as e:
        print(f"Loi doc file {e}")
        return None


## 2. Tính điểm trung bình
def tinh_diem_trung_binh(diem_python, diem_csdl):
    return (diem_python + diem_csdl) / 2


## 3. Xếp loại sinh viên
def xep_loai(diem_trung_binh):
    if diem_trung_binh >= 8.0:
        return "Gioi"
    elif diem_trung_binh >= 6.5:
        return "Kha"
    elif diem_trung_binh >= 5.0:
        return "Trung binh"
    else:
        return "Yeu"


## 4. Hiển thị danh sách sinh viên
def hien_thi_danh_sach(danh_sach):
    print("\n" + "=" * 90)
    print("             CHƯƠNG TRÌNH QUẢN LÝ ĐIỂM SINH VIÊN")
    print("=" * 90)

    print(
        f"{'Mã SV':<10}"
        f"{'Họ tên':<20}"
        f"{'Điểm Python':<15}"
        f"{'Điểm CSDL':<15}"
        f"{'Điểm TB':<12}"
        f"{'Xếp loại':<12}"
    )

    print("-" * 90)

    for sv in danh_sach:
        diem_tb = tinh_diem_trung_binh(
            sv["diem_python"], sv["diem_cSDL"]
        )

        print(
            f"{sv['ma_sv']:<10}"
            f"{sv['ho_ten']:<20}"
            f"{sv['diem_python']:<15.2f}"
            f"{sv['diem_cSDL']:<15.2f}"
            f"{diem_tb:<12.2f}"
            f"{xep_loai(diem_tb):<12}"
        )

    print("=" * 90)


##5.  Tìm sinh viên có điểm trung bình cao nhất
def tim_sinh_vien_cao_nhat(danh_sach):
    if not danh_sach:
        print("Không có dữ liệu sinh viên!")
        return []

    diem_cao_nhat = max(
        tinh_diem_trung_binh(sv["diem_python"], sv["diem_cSDL"])
        for sv in danh_sach
    )

    ket_qua = []

    for sv in danh_sach:
        diem_tb = tinh_diem_trung_binh(
            sv["diem_python"], sv["diem_cSDL"]
        )

        if diem_tb == diem_cao_nhat:
            ket_qua.append(sv)

    print("\nSINH VIÊN CÓ ĐIỂM TRUNG BÌNH CAO NHẤT")

    for sv in ket_qua:
        print(
            f"{sv['ma_sv']} - {sv['ho_ten']} - "
            f"Điểm trung bình: {diem_cao_nhat:.2f}"
        )

    return ket_qua


##6.  Ghi báo cáo result/baocao.txt
def ghi_bao_cao(danh_sach):
    if not danh_sach:
        print("Không có dữ liệu để ghi báo cáo!")
        return

    diem_cao_nhat = max(
        tinh_diem_trung_binh(sv["diem_python"], sv["diem_cSDL"])
        for sv in danh_sach
    )

    sinh_vien_cao_nhat = [
        sv for sv in danh_sach
        if tinh_diem_trung_binh(
            sv["diem_python"], sv["diem_cSDL"]
        ) == diem_cao_nhat
    ]

    try:
        DUONG_DAN_BAO_CAO.parent.mkdir(parents=True, exist_ok=True)

        with open(DUONG_DAN_BAO_CAO, "w", encoding="utf-8") as file:
            file.write("===== BAO CAO QUAN LY DIEM SINH VIEN =====\n\n")
            file.write(f"Tong so sinh vien: {len(danh_sach)}\n")
            file.write(f"Diem trung binh cao nhat: {diem_cao_nhat:.2f}\n")

            file.write("\nDanh sach sinh vien dat ket qua cao nhat:\n")

            for sv in sinh_vien_cao_nhat:
                file.write(f"Ma sinh vien: {sv['ma_sv']}\n")
                file.write(f"Ho ten: {sv['ho_ten']}\n")
                file.write(f"Diem Python: {sv['diem_python']:.2f}\n")
                file.write(f"Diem CSDL: {sv['diem_cSDL']:.2f}\n")
                file.write(f"Diem trung binh: {diem_cao_nhat:.2f}\n")
                file.write("-" * 40 + "\n")

        print(f"\nDa luu bao cao tai: {DUONG_DAN_BAO_CAO}")

    except OSError as e:
        print(f"Loi ghi bao cao: {e}")


##7.  Hàm main chương trình
def main():
    print("===== QUAN LY DIEM SINH VIEN =====")

    danh_sach = doc_du_lieu(DUONG_DAN_CSV)

    if danh_sach is None:
        return

    if not danh_sach:
        print("Khong co du lieu sinh vien hop le!")
        return

    hien_thi_danh_sach(danh_sach)
    tim_sinh_vien_cao_nhat(danh_sach)
    ghi_bao_cao(danh_sach)


if __name__ == "__main__":
    main()
