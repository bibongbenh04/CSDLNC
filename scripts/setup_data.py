import os
import django
import sys
# Thêm thư mục gốc của project vào sys.path
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'saka_project.settings')
django.setup()

from django.contrib.auth.models import User
from academic.models import *


# Create PhanHieu
ph1 = PhanHieu.objects.create(MAPH='PH01', TENPH='Phân hiệu chính')
ph2 = PhanHieu.objects.create(MAPH='PH02', TENPH='Phân hiệu chi nhánh')

# Create Khoa
khoa1 = Khoa.objects.create(MAKHOA='K01', TENKHOA='Khoa Công nghệ Thông tin')
khoa2 = Khoa.objects.create(MAKHOA='K02', TENKHOA='Khoa Kinh tế')

# Create Lop
lop1 = Lop.objects.create(MALOP='L001', TENLOP='Lớp IT19A', KHOAHOC='2019', MAKHOA=khoa1, MAPH=ph1)
lop2 = Lop.objects.create(MALOP='L002', TENLOP='Lớp IT20A', KHOAHOC='2020', MAKHOA=khoa1, MAPH=ph1)

# Create MonHoc
mh1 = MonHoc.objects.create(MAMH='MH01', TENMH='Lập trình Python', SOTIET_LT=30, SOTIET_TH=30, SOTINCHI=3, MAKHOA=khoa1)
mh2 = MonHoc.objects.create(MAMH='MH02', TENMH='Cơ sở dữ liệu', SOTIET_LT=30, SOTIET_TH=15, SOTINCHI=3, MAKHOA=khoa1)
mh3 = MonHoc.objects.create(MAMH='MH03', TENMH='Lập trình Web', SOTIET_LT=30, SOTIET_TH=30, SOTINCHI=3, MAKHOA=khoa1)

# Create GiangVien with User
user_gv = User.objects.create_user(username='instructor1', password='123456', is_staff=False)
gv1 = GiangVien.objects.create(
    MAGV='GV01',
    MAKHOA=khoa1,
    HO='Nguyễn',
    TEN='Văn A',
    HOCVI='Thạc sĩ',
    HOCHAM='Giảng viên',
    CHUYENMON='Lập trình',
    MAPH=ph1,
    user=user_gv
)

# Create SinhVien with User
user_sv = User.objects.create_user(username='student1', password='123456', is_staff=False)
sv1 = SinhVien.objects.create(
    MASV='SV001',
    HO='Trần',
    TEN='Văn B',
    MALOP=lop1,
    PHAI=False,
    NGAYSINH='2001-05-15',
    DIACHI='Hà Nội',
    DANGHIHOC=True,
    MAPH=ph1,
    user=user_sv
)

sv2 = SinhVien.objects.create(
    MASV='SV002',
    HO='Lê',
    TEN='Thị C',
    MALOP=lop1,
    PHAI=True,
    NGAYSINH='2002-03-20',
    DIACHI='TP HCM',
    DANGHIHOC=True,
    MAPH=ph1
)

# Create LopTinChi
loptc1 = LopTinChi.objects.create(
    NIENKHOA='2023-2024',
    HOCKY=1,
    MAMH=mh1,
    NHOM=1,
    MAGV=gv1,
    SOSVTOITHIEU=30,
    HUYLOP=False,
    MAPH=ph1
)

# Create DangKy
DangKy.objects.create(MALTC=loptc1, MASV=sv1, HUYDANGKY=False)
DangKy.objects.create(MALTC=loptc1, MASV=sv2, HUYDANGKY=False)

# Create Diem
Diem.objects.create(MALTC=loptc1, MASV=sv1, DIEM_CC=8, DIEM_GK=7.5, DIEM_CK=8.0, DIEM_TK=7.85)
Diem.objects.create(MALTC=loptc1, MASV=sv2, DIEM_CC=9, DIEM_GK=8.5, DIEM_CK=9.0, DIEM_TK=8.85)

# Create Admin User
User.objects.create_superuser(username='admin1', email='admin@saka.com', password='123456')

print("Dữ liệu test đã được tạo thành công!")
