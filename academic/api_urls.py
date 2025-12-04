from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .api_views import (
    SinhVienViewSet, GiangVienViewSet, MonHocViewSet,
    LopTinChiViewSet, DiemViewSet, DangKyViewSet
)

router = DefaultRouter()
router.register(r'sinhvien', SinhVienViewSet)
router.register(r'giangvien', GiangVienViewSet)
router.register(r'monhoc', MonHocViewSet)
router.register(r'loptinchi', LopTinChiViewSet)
router.register(r'diem', DiemViewSet)
router.register(r'dangky', DangKyViewSet)

urlpatterns = [
    path('', include(router.urls)),
]
