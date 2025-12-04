from django.db import models
from django.contrib.auth.models import User
from datetime import datetime


class PhanHieu(models.Model):
    MAPH = models.CharField(max_length=10, primary_key=True)
    TENPH = models.CharField(max_length=50, unique=True)

    class Meta:
        db_table = 'PHANHIEU'
        verbose_name_plural = 'Phân hiệu'

    def __str__(self):
        return self.TENPH


class Khoa(models.Model):
    MAKHOA = models.CharField(max_length=10, primary_key=True)
    TENKHOA = models.CharField(max_length=50, unique=True)

    class Meta:
        db_table = 'KHOA'
        verbose_name_plural = 'Khoa'

    def __str__(self):
        return self.TENKHOA


class Lop(models.Model):
    MALOP = models.CharField(max_length=10, primary_key=True)
    TENLOP = models.CharField(max_length=50, unique=True)
    KHOAHOC = models.CharField(max_length=10)
    MAKHOA = models.ForeignKey(Khoa, on_delete=models.CASCADE)
    MAPH = models.ForeignKey(PhanHieu, on_delete=models.CASCADE)

    class Meta:
        db_table = 'LOP'
        verbose_name_plural = 'Lớp'

    def __str__(self):
        return self.TENLOP


class GiangVien(models.Model):
    MAGV = models.CharField(max_length=10, primary_key=True)
    MAKHOA = models.ForeignKey(Khoa, on_delete=models.CASCADE)
    HO = models.CharField(max_length=50)
    TEN = models.CharField(max_length=50)
    HOCVI = models.CharField(max_length=20, null=True, blank=True)
    HOCHAM = models.CharField(max_length=20, null=True, blank=True)
    CHUYENMON = models.CharField(max_length=50)
    MAPH = models.ForeignKey(PhanHieu, on_delete=models.CASCADE)
    user = models.OneToOneField(User, on_delete=models.SET_NULL, null=True, blank=True)

    class Meta:
        db_table = 'GIANGVIEN'
        verbose_name_plural = 'Giảng viên'

    def __str__(self):
        return f"{self.HO} {self.TEN}"

    def hoten(self):
        return f"{self.HO} {self.TEN}"


class SinhVien(models.Model):
    MASV = models.CharField(max_length=10, primary_key=True)
    HO = models.CharField(max_length=50)
    TEN = models.CharField(max_length=50)
    MALOP = models.ForeignKey(Lop, on_delete=models.CASCADE)
    PHAI = models.BooleanField(default=False)  # False=Nam, True=Nu
    NGAYSINH = models.DateTimeField(null=True, blank=True)
    DIACHI = models.CharField(max_length=100, blank=True)
    DANGHIHOC = models.BooleanField(default=True)
    PASSWORD = models.CharField(max_length=40, default='')
    MAPH = models.ForeignKey(PhanHieu, on_delete=models.CASCADE)
    user = models.OneToOneField(User, on_delete=models.SET_NULL, null=True, blank=True)

    class Meta:
        db_table = 'SINHVIEN'
        verbose_name_plural = 'Sinh viên'

    def __str__(self):
        return f"{self.HO} {self.TEN}"

    def hoten(self):
        return f"{self.HO} {self.TEN}"


class MonHoc(models.Model):
    MAMH = models.CharField(max_length=10, primary_key=True)
    TENMH = models.CharField(max_length=50, unique=True)
    SOTIET_LT = models.IntegerField()
    SOTIET_TH = models.IntegerField()
    SOTINCHI = models.IntegerField()
    MAKHOA = models.ForeignKey(Khoa, on_delete=models.CASCADE)

    class Meta:
        db_table = 'MONHOC'
        verbose_name_plural = 'Môn học'

    def __str__(self):
        return self.TENMH


class LopTinChi(models.Model):
    MALTC = models.AutoField(primary_key=True)
    NIENKHOA = models.CharField(max_length=9)
    HOCKY = models.IntegerField()
    MAMH = models.ForeignKey(MonHoc, on_delete=models.CASCADE)
    NHOM = models.IntegerField()
    MAGV = models.ForeignKey(GiangVien, on_delete=models.CASCADE)
    SOSVTOITHIEU = models.SmallIntegerField()
    HUYLOP = models.BooleanField(default=False)
    MAPH = models.ForeignKey(PhanHieu, on_delete=models.CASCADE)

    class Meta:
        db_table = 'LOPTINCHI'
        verbose_name_plural = 'Lớp tín chỉ'
        unique_together = ('NIENKHOA', 'HOCKY', 'MAMH', 'NHOM')

    def __str__(self):
        return f"{self.MAMH.TENMH} - Nhóm {self.NHOM}"

    def soluong_dky(self):
        return self.dangky_set.filter(HUYDANGKY=False).count()


class DangKy(models.Model):
    MALTC = models.ForeignKey(LopTinChi, on_delete=models.CASCADE)
    MASV = models.ForeignKey(SinhVien, on_delete=models.CASCADE)
    HUYDANGKY = models.BooleanField(default=False)

    class Meta:
        db_table = 'DANGKY'
        verbose_name_plural = 'Đăng ký'
        unique_together = ('MALTC', 'MASV')

    def __str__(self):
        return f"{self.MASV.hoten()} - {self.MALTC.MAMH.TENMH}"


class Diem(models.Model):
    MALTC = models.ForeignKey(LopTinChi, on_delete=models.CASCADE)
    MASV = models.ForeignKey(SinhVien, on_delete=models.CASCADE)
    DIEM_CC = models.IntegerField(null=True, blank=True)
    DIEM_GK = models.FloatField(null=True, blank=True)
    DIEM_CK = models.FloatField(null=True, blank=True)
    DIEM_TK = models.FloatField(null=True, blank=True)
    DIEM_CC_MongoID = models.CharField(max_length=100, null=True, blank=True)
    DIEM_GK_MongoID = models.CharField(max_length=100, null=True, blank=True)
    DIEM_CK_MongoID = models.CharField(max_length=100, null=True, blank=True)

    class Meta:
        db_table = 'DIEM'
        verbose_name_plural = 'Điểm'
        unique_together = ('MALTC', 'MASV')

    def __str__(self):
        return f"Điểm {self.MASV.hoten()} - {self.MALTC.MAMH.TENMH}"


class HocPhi(models.Model):
    MASV = models.ForeignKey(SinhVien, on_delete=models.CASCADE)
    NIENKHOA = models.CharField(max_length=9)
    HOCKY = models.IntegerField()
    HOCPHI = models.IntegerField()

    class Meta:
        db_table = 'HOCPHI'
        verbose_name_plural = 'Học phí'
        unique_together = ('MASV', 'NIENKHOA', 'HOCKY')

    def __str__(self):
        return f"{self.MASV.hoten()} - {self.NIENKHOA}"
