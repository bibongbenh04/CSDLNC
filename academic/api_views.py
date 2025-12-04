from rest_framework import serializers, viewsets, status
from rest_framework.decorators import action
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated
from .models import (
    SinhVien, GiangVien, MonHoc, LopTinChi, DangKy, Diem
)


class SinhVienSerializer(serializers.ModelSerializer):
    class Meta:
        model = SinhVien
        fields = ['MASV', 'HO', 'TEN', 'MALOP', 'NGAYSINH', 'DIACHI']


class GiangVienSerializer(serializers.ModelSerializer):
    class Meta:
        model = GiangVien
        fields = ['MAGV', 'HO', 'TEN', 'MAKHOA', 'CHUYENMON', 'HOCVI', 'HOCHAM']


class MonHocSerializer(serializers.ModelSerializer):
    class Meta:
        model = MonHoc
        fields = ['MAMH', 'TENMH', 'SOTIET_LT', 'SOTIET_TH', 'SOTINCHI', 'MAKHOA']


class LopTinChiSerializer(serializers.ModelSerializer):
    mamh_name = serializers.CharField(source='MAMH.TENMH', read_only=True)
    gv_name = serializers.CharField(source='MAGV.hoten', read_only=True)
    
    class Meta:
        model = LopTinChi
        fields = ['MALTC', 'NIENKHOA', 'HOCKY', 'MAMH', 'mamh_name', 'NHOM', 'MAGV', 'gv_name', 'SOSVTOITHIEU']


class DiemSerializer(serializers.ModelSerializer):
    class Meta:
        model = Diem
        fields = ['MALTC', 'MASV', 'DIEM_CC', 'DIEM_GK', 'DIEM_CK', 'DIEM_TK']


class DangKySerializer(serializers.ModelSerializer):
    class Meta:
        model = DangKy
        fields = ['MALTC', 'MASV', 'HUYDANGKY']



class SinhVienViewSet(viewsets.ModelViewSet):
    queryset = SinhVien.objects.all()
    serializer_class = SinhVienSerializer
    permission_classes = [IsAuthenticated]


class GiangVienViewSet(viewsets.ModelViewSet):
    queryset = GiangVien.objects.all()
    serializer_class = GiangVienSerializer
    permission_classes = [IsAuthenticated]


class MonHocViewSet(viewsets.ModelViewSet):
    queryset = MonHoc.objects.all()
    serializer_class = MonHocSerializer
    permission_classes = [IsAuthenticated]


class LopTinChiViewSet(viewsets.ModelViewSet):
    queryset = LopTinChi.objects.all()
    serializer_class = LopTinChiSerializer
    permission_classes = [IsAuthenticated]


class DiemViewSet(viewsets.ModelViewSet):
    queryset = Diem.objects.all()
    serializer_class = DiemSerializer
    permission_classes = [IsAuthenticated]
    
    @action(detail=False, methods=['post'])
    def update_diem(self, request):
        maltc_id = request.data.get('maltc_id')
        masv_id = request.data.get('masv_id')
        diem_cc = request.data.get('diem_cc')
        diem_gk = request.data.get('diem_gk')
        diem_ck = request.data.get('diem_ck')
        
        try:
            diem = Diem.objects.get(MALTC_id=maltc_id, MASV_id=masv_id)
            
            if diem_cc is not None:
                diem.DIEM_CC = diem_cc
            if diem_gk is not None:
                diem.DIEM_GK = diem_gk
            if diem_ck is not None:
                diem.DIEM_CK = diem_ck
            
            if diem.DIEM_CC and diem.DIEM_GK and diem.DIEM_CK:
                diem.DIEM_TK = (diem.DIEM_CC * 0.2 + diem.DIEM_GK * 0.3 + diem.DIEM_CK * 0.5)
            
            diem.save()
            return Response({'success': True})
        
        except Diem.DoesNotExist:
            return Response({'error': 'Diem not found'}, status=status.HTTP_404_NOT_FOUND)


class DangKyViewSet(viewsets.ModelViewSet):
    queryset = DangKy.objects.all()
    serializer_class = DangKySerializer
    permission_classes = [IsAuthenticated]
    
    @action(detail=False, methods=['post'])
    def register(self, request):
        maltc_id = request.data.get('maltc_id')
        masv_id = request.data.get('masv_id')
        
        try:
            loptc = LopTinChi.objects.get(MALTC=maltc_id)
            sinhvien = SinhVien.objects.get(MASV=masv_id)
            
            dky, created = DangKy.objects.get_or_create(MALTC=loptc, MASV=sinhvien)
            
            if not created and dky.HUYDANGKY:
                dky.HUYDANGKY = False
                dky.save()
            
            return Response({'success': True, 'created': created})
        
        except Exception as e:
            return Response({'error': str(e)}, status=status.HTTP_400_BAD_REQUEST)
