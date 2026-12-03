
import unittest

from src.main import tinh_diem_trung_binh, xep_loai


class TestQuanLyDiem(unittest.TestCase):

    def test_tinh_diem_trung_binh(self):
        ket_qua = tinh_diem_trung_binh(8.0, 7.0)
        self.assertEqual(ket_qua, 7.5)

    def test_xep_loai_gioi(self):
        self.assertEqual(xep_loai(8.0), "Gioi")

    def test_xep_loai_kha(self):
        self.assertEqual(xep_loai(6.5), "Kha")

    def test_xep_loai_trung_binh(self):
        self.assertEqual(xep_loai(5.0), "Trung binh")

    def test_xep_loai_yeu(self):
        self.assertEqual(xep_loai(4.0), "Yeu")


if __name__ == "__main__":
    unittest.main()


import os


def ghi_bao_cao(danh_sach):
    os.makedirs("result", exist_ok=True)

    if not danh_sach:
        with open("result/baocao.txt", "w", encoding="utf-8") as f:
            f.write("BAO CAO KET QUA HOC TAP\n")
            f.write("Tong so sinh vien: 0\n")
            f.write("Khong co du lieu sinh vien.\n")
        return

    sinh_vien_cao_nhat = max(
        danh_sach,
        key=lambda sv: sv["diem_tb"]
    )

    diem_cao_nhat = sinh_vien_cao_nhat["diem_tb"]

    with open("result/baocao.txt", "w", encoding="utf-8") as f:
        f.write("BAO CAO KET QUA HOC TAP\n")
        f.write("========================\n")
        f.write(f"Tong so sinh vien: {len(danh_sach)}\n")
        f.write(f"Diem trung binh cao nhat: {diem_cao_nhat}\n")
        f.write(
            f"Sinh vien dat ket qua cao nhat: "
            f"{sinh_vien_cao_nhat['ho_ten']}\n"
        )

