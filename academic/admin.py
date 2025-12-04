from django.contrib import admin
from .models import (
    PhanHieu, Khoa, Lop, GiangVien, SinhVien, MonHoc,
    LopTinChi, DangKy, Diem, HocPhi
)

admin.site.site_header = "Quản lý Đào tạo SAKA"
admin.site.site_title = "SAKA Admin"

@admin.register(PhanHieu)
class PhanHieuAdmin(admin.ModelAdmin):
    list_display = ('MAPH', 'TENPH')
    search_fields = ('TENPH',)

@admin.register(Khoa)
class KhoaAdmin(admin.ModelAdmin):
    list_display = ('MAKHOA', 'TENKHOA')
    search_fields = ('TENKHOA',)

@admin.register(Lop)
class LopAdmin(admin.ModelAdmin):
    list_display = ('MALOP', 'TENLOP', 'MAKHOA', 'KHOAHOC')
    search_fields = ('TENLOP',)
    list_filter = ('MAKHOA',)

@admin.register(GiangVien)
class GiangVienAdmin(admin.ModelAdmin):
    list_display = ('MAGV', 'HO', 'TEN', 'MAKHOA', 'CHUYENMON')
    search_fields = ('HO', 'TEN', 'CHUYENMON')
    list_filter = ('MAKHOA',)

@admin.register(SinhVien)
class SinhVienAdmin(admin.ModelAdmin):
    list_display = ('MASV', 'HO', 'TEN', 'MALOP', 'DANGHIHOC')
    search_fields = ('MASV', 'HO', 'TEN')
    list_filter = ('MALOP', 'DANGHIHOC')

@admin.register(MonHoc)
class MonHocAdmin(admin.ModelAdmin):
    list_display = ('MAMH', 'TENMH', 'SOTINCHI', 'MAKHOA')
    search_fields = ('TENMH',)
    list_filter = ('MAKHOA',)

@admin.register(LopTinChi)
class LopTinChiAdmin(admin.ModelAdmin):
    list_display = ('MALTC', 'MAMH', 'NIENKHOA', 'HOCKY', 'MAGV', 'HUYLOP')
    search_fields = ('MAMH__TENMH',)
    list_filter = ('NIENKHOA', 'HOCKY', 'HUYLOP')

@admin.register(DangKy)
class DangKyAdmin(admin.ModelAdmin):
    list_display = ('MALTC', 'MASV', 'HUYDANGKY')
    list_filter = ('HUYDANGKY',)

@admin.register(Diem)
class DiemAdmin(admin.ModelAdmin):
    list_display = ('MALTC', 'MASV', 'DIEM_CC', 'DIEM_GK', 'DIEM_CK', 'DIEM_TK')
    list_filter = ('MALTC__NIENKHOA',)

@admin.register(HocPhi)
class HocPhiAdmin(admin.ModelAdmin):
    list_display = ('MASV', 'NIENKHOA', 'HOCKY', 'HOCPHI')
    list_filter = ('NIENKHOA', 'HOCKY')
