from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.db.models import *
from django.utils.decorators import method_decorator
from django.views.generic import ListView, DetailView
from django.http import JsonResponse, FileResponse, HttpResponse, Http404
from django.core.files.storage import default_storage
from django.views.decorators.csrf import csrf_exempt
from academic.mongomodels import *
from datetime import datetime, timedelta
import json
from pymongo import MongoClient
from bson import ObjectId
import os
from minio import Minio

from .models import (
    SinhVien, GiangVien, PhanHieu, Khoa, Lop, MonHoc,
    LopTinChi, DangKy, Diem, HocPhi
)
from .forms import LoginForm, DiemForm, FileUploadForm

def parse_minio_url(url):
    """
    Chuyển minio://bucket_name/object_name -> bucket_name, object_name
    """
    if not url.startswith("minio://"):
        raise ValueError("URL không hợp lệ")
    path = url[len("minio://"):]  # bỏ prefix
    parts = path.split("/", 1)
    if len(parts) != 2:
        raise ValueError("URL không hợp lệ")
    bucket_name, object_name = parts
    return bucket_name, object_name

@login_required
def download_pdf(request, mongo_id):  # add mongo_id here
    if not mongo_id:
        raise Http404("File không tồn tại")

    try:
        pdf_record = PdfScan.objects.get(MongoID=mongo_id)
        # Download từ MinIO
        bucket_name, object_name = parse_minio_url(pdf_record.FileScan)
        response = minio_client.get_object(bucket_name, object_name)
        data = response.read()
        response.close()
        response.release_conn()

        return HttpResponse(data, content_type='application/pdf')
    except PdfScan.DoesNotExist:
        raise Http404("File không tồn tại")
from django.urls import reverse

@login_required
def download_tailieu(request, mongo_id):
    if not mongo_id:
        raise Http404("File không tồn tại")

    try:
        doc = TaiLieu.objects.get(MongoID=mongo_id)
        bucket_name, object_name = parse_minio_url(doc.FilePath)
        response = minio_client.get_object(bucket_name, object_name)
        data = response.read()
        response.close()
        response.release_conn()

        # content type
        content_type = "application/pdf" if doc.FileType == "pdf" else "video/mp4"

        # 🔥 Sinh URL đến tài liệu này (relative URL)
        tailieu_url = reverse("download_tailieu", args=[mongo_id])

        # Ghi nhật ký
        log_student_action(
            history_collection,
            request,
            masv=request.user.sinhvien.MASV,
            action="Xem/Tải Tài Liệu",
            details={
                "MongoID": mongo_id,
                "FileName": doc.FileName if hasattr(doc, "FileName") else "",
                "FileType": doc.FileType,
                "FilePath": doc.FilePath,   # hoặc lưu MinIO path
                "Link": tailieu_url         # 🌟 thêm link tài liệu
            }
        )

        return HttpResponse(data, content_type=content_type)

    except TaiLieu.DoesNotExist:
        raise Http404("File không tồn tại")

# ==================== Authentication Views ====================

def login_view(request):
    if request.method == 'POST':
        form = LoginForm(request.POST)
        if form.is_valid():
            username = form.cleaned_data['username']
            password = form.cleaned_data['password']
            user = authenticate(request, username=username, password=password)
            
            if user is not None:
                login(request, user)
                # Determine user role
                if hasattr(user, 'sinhvien'):
                    return redirect('student_dashboard')
                elif hasattr(user, 'giangvien'):
                    return redirect('instructor_dashboard')
                elif user.is_staff:
                    return redirect('admin_dashboard')
                else:
                    return redirect('dashboard')
            else:
                messages.error(request, 'Tên đăng nhập hoặc mật khẩu không đúng')
    else:
        form = LoginForm()
    
    return render(request, 'academic/login.html', {'form': form})


def logout_view(request):
    logout(request)
    return redirect('login')


# ==================== Student Views ====================
@login_required(login_url='login')
def student_tailieu(request, mamh):
    masv = request.user.sinhvien.MASV # hoặc request.user.MASV tùy cấu trúc

    ltc = LopTinChi.objects.filter(MAMH=mamh).first()
    uploaded_files = TaiLieu.objects.filter(MAMH=mamh)
     # Lấy tên môn học (nếu có LTC / MAMH)
    tenmh = ltc.MAMH.TENMH if ltc else "Không xác định"
    # Ghi nhật ký đúng chuẩn
    log_student_action(
        history_collection,
        request,
        masv=masv,
        action="Xem tài liệu môn học",
        details={
            "MÃ MH": mamh,
            "TÊN MH": tenmh
            }
    )

    return render(request, 'academic/student/tailieu.html', {
        'ltc': ltc,
        'uploaded_files': uploaded_files
    })

@login_required(login_url='login')
def student_dashboard(request):
    try:
        sinhvien = request.user.sinhvien
    except:
        return redirect('login')
    
    # Lấy thông tin lớp học
    lop = sinhvien.MALOP
    
    # Lấy các lớp tín chỉ đang đăng ký
    dky_count = DangKy.objects.filter(MASV=sinhvien, HUYDANGKY=False).count()
    
    # Lấy tín chỉ tích lũy
    monhoc_count = MonHoc.objects.all().count()
    
    # Lấy điểm trung bình
    diems = Diem.objects.filter(MASV=sinhvien)
    diem_tb = 0
    if diems.exists():
        diem_tk_list = [d.DIEM_TK for d in diems if d.DIEM_TK]
        if diem_tk_list:
            diem_tb = sum(diem_tk_list) / len(diem_tk_list)
    
    context = {
        'sinhvien': sinhvien,
        'lop': lop,
        'dky_count': dky_count,
        'monhoc_count': monhoc_count,
        'diem_tb': round(diem_tb, 2)
    }
    
    return render(request, 'academic/student/dashboard.html', context)


@login_required(login_url='login')
def student_courses(request):
    try:
        sinhvien = request.user.sinhvien
    except:
        return redirect('login')
    
    # Lấy các lớp tín chỉ sinh viên đã đăng ký
    dky_list = DangKy.objects.filter(MASV=sinhvien, HUYDANGKY=False).select_related(
        'MALTC', 'MALTC__MAMH', 'MALTC__MAGV'
    )
    
    courses = []
    for dky in dky_list:
        loptc = dky.MALTC
        courses.append({
            'MAMH': loptc.MAMH.MAMH,
            'MALTC': loptc.MALTC,
            'TENMH': loptc.MAMH.TENMH,
            'MAGV': loptc.MAGV.hoten(),
            'NIENKHOA': loptc.NIENKHOA,
            'HOCKY': loptc.HOCKY,
            'SOTINCHI': loptc.MAMH.SOTINCHI,
        })
    
    context = {
        'sinhvien': sinhvien,
        'courses': courses
    }
    
    return render(request, 'academic/student/courses.html', context)



@login_required(login_url='login')
def student_grades(request):
    try:
        sinhvien = request.user.sinhvien
    except:
        return redirect('login')
    
    diems = Diem.objects.filter(MASV=sinhvien).select_related(
        'MALTC', 'MALTC__MAMH'
    )
    
    grades = []
    for diem in diems:
        grades.append({
            'MAMH': diem.MALTC.MAMH.MAMH,
            'TENMH': diem.MALTC.MAMH.TENMH,
            'DIEM_CC': diem.DIEM_CC or 'N/A',
            'DIEM_GK': diem.DIEM_GK or 'N/A',
            'DIEM_CK': diem.DIEM_CK or 'N/A',
            'DIEM_TK': diem.DIEM_TK or 'N/A',
            'MALTC': diem.MALTC_id or 'N/A',
            'MASV': diem.MASV_id or 'N/A',
            'DIEM_CC_MongoID': diem.DIEM_CC_MongoID or '',
            'DIEM_GK_MongoID': diem.DIEM_GK_MongoID or '',
            'DIEM_CK_MongoID': diem.DIEM_CK_MongoID or '',
        })
    
    context = {
        'sinhvien': sinhvien,
        'grades': grades
    }
    
    return render(request, 'academic/student/grades.html', context)


MONGODB_URI = os.environ.get('MONGODB_URI', 'mongodb://localhost:27017')
client = MongoClient(MONGODB_URI)

db = client['SAKA']

mongo_client = MongoClient("mongodb://localhost:27017/")
mongo_db = mongo_client["university"]
mongo_files = mongo_db["grade_files"]

history_collection = mongo_db["HISTORY_SV"]
tailieu_collection = mongo_client['school']['TAILIEU_MONHOC']

from datetime import datetime

@login_required
def activity_logs(request):
    try:
        masv_filter = request.user.sinhvien.MASV
    except Exception:
        return HttpResponse("Tài khoản hiện tại không phải sinh viên!", status=403)

    query = {}
    if masv_filter:
        query["MASV"] = masv_filter

    logs = list(history_collection.find(query).sort("TimeStamp", -1))

    # Gắn thêm Họ Tên từ SQL
    for log in logs:
        masv = log.get("MASV")
        try:
            sv = SinhVien.objects.get(MASV=masv)
            log["HoTen"] = f"{sv.HO} {sv.TEN}"
        except SinhVien.DoesNotExist:
            log["HoTen"] = "(Không tìm thấy)"

    return render(request, "academic/student/activity_logs.html", {
        "logs": logs,
        "masv_filter": masv_filter
    })

def log_student_action(collection, request, masv, action, details=None):
    log = {
        "MASV": masv,
        "Action": action,
        "Details": details or {},
        "TimeStamp": datetime.utcnow(),
        "IP": request.META.get("REMOTE_ADDR"),
        "UserAgent": request.META.get("HTTP_USER_AGENT")
    }
    print(">>> LOGGING:", log)
    collection.insert_one(log)

minio_client = Minio(
    "127.0.0.1:9000",     # host local
    access_key="minioadmin",
    secret_key="minioadmin",
    secure=False            # local không dùng HTTPS
)

@csrf_exempt
@login_required
def upload_pdf(request):
    """
    Upload PDF cho từng loại điểm: cc, gk, ck
    """
    if request.method != 'POST':
        return JsonResponse({'success': False, 'error': 'Phương thức không hợp lệ'})

    try:
        maltc = request.POST.get('maltc_id')
        masv = request.POST.get('masv_id')
        diem_type = request.POST.get('diem_type')  # 'cc', 'gk', 'ck'
        pdf_file = request.FILES.get('pdf_file')

        if not all([maltc, masv, diem_type, pdf_file]):
            return JsonResponse({'success': False, 'error': 'Thiếu dữ liệu bắt buộc'})

        # Lưu tạm file local
        upload_dir = f'media/diem_scan/{masv}/{diem_type}/'
        os.makedirs(upload_dir, exist_ok=True)
        file_path = os.path.join(upload_dir, f"{masv}_{maltc}_{diem_type}.pdf")
        with open(file_path, 'wb+') as f:
            for chunk in pdf_file.chunks():
                f.write(chunk)

        # Upload lên MinIO
        bucket_name = "diem-scan"
        object_name = f"{masv}/{diem_type}/{masv}_{maltc}_{diem_type}.pdf"

        if not minio_client.bucket_exists(bucket_name):
            minio_client.make_bucket(bucket_name)

        minio_client.fput_object(
            bucket_name=bucket_name,
            object_name=object_name,
            file_path=file_path,
            content_type="application/pdf"
        )

        # Lưu record vào MongoDB
        mongo_id = str(ObjectId())
        pdf_record = PdfScan(
            MongoID=mongo_id,
            FileScan=f"minio://{bucket_name}/{object_name}",
            Timestamp=datetime.utcnow()
        )
        pdf_record.save()
        # Cập nhật SQL dựa theo loại điểm
        diem_obj = Diem.objects.get(MALTC_id=maltc, MASV_id=masv)
        if diem_type == 'cc':
            diem_obj.DIEM_CC_MongoID = mongo_id
        elif diem_type == 'gk':
            diem_obj.DIEM_GK_MongoID = mongo_id
        elif diem_type == 'ck':
            diem_obj.DIEM_CK_MongoID = mongo_id
        else:
            return JsonResponse({'success': False, 'error': 'Loại điểm không hợp lệ'})
        diem_obj.save()
        return JsonResponse({'success': True})

    except Exception as e:
        return JsonResponse({'success': False, 'error': str(e)})

@login_required(login_url='login')
def grade_detail(request, maltc, masv):
    grade = get_object_or_404(Diem, MALTC=maltc, MASV=masv)

    def get_file(mongo_id):
        if not mongo_id:
            return None

        try:
            # Lấy document trong MongoEngine
            doc = PdfScan.objects.get(MongoID=mongo_id)

            # Parse đường dẫn MinIO
            bucket, object_name = parse_minio_url(doc.FileScan)

            # Tạo link xem file (presigned URL)
            presigned_url = minio_client.get_presigned_url(
                "GET",
                bucket_name=bucket,
                object_name=object_name,
                expires=timedelta(hours=1)   # 5 phút
            )

            # Trả về tên file + url
            filename = object_name.split("/")[-1]

            return {
                "name": filename,
                "url": presigned_url
            }

        except PdfScan.DoesNotExist:
            return None

    context = {
        "grade": grade,
        "cc_file": get_file(grade.DIEM_CC_MongoID),
        "gk_file": get_file(grade.DIEM_GK_MongoID),
        "ck_file": get_file(grade.DIEM_CK_MongoID),
    }
    lop = LopTinChi.objects.select_related("MAMH").get(MALTC=maltc)
    ten_mon = lop.MAMH.TENMH
    log_student_action(
        history_collection,
        request,
        masv=masv,
        action="Xem chi tiết điểm",
        details={
            "Tên Môn Học": str(ten_mon)
            }
    )

    return render(request, "academic/student/grade_detail.html", context)


@login_required(login_url='login')
def student_registration(request):
    try:
        sinhvien = request.user.sinhvien
    except:
        return redirect('login')
    
    # Lấy các lớp tín chỉ có sẵn
    loptc_list = LopTinChi.objects.filter(HUYLOP=False).select_related(
        'MAMH', 'MAGV'
    )
    
    # Kiểm tra xem sinh viên đã đăng ký chưa
    already_registered = DangKy.objects.filter(
        MASV=sinhvien, HUYDANGKY=False
    ).values_list('MALTC_id', flat=True)
    
    classes = []
    for loptc in loptc_list:
        soluong_dky = loptc.soluong_dky()
        con_cho = loptc.SOSVTOITHIEU - soluong_dky
        
        classes.append({
            'MALTC': loptc.MALTC,
            'TENMH': loptc.MAMH.TENMH,
            'SOTINCHI': loptc.MAMH.SOTINCHI,
            'NHOM': loptc.NHOM,
            'MAGV': loptc.MAGV.hoten(),
            'NIENKHOA': loptc.NIENKHOA,
            'HOCKY': loptc.HOCKY,
            'SOLUONG_DKY': soluong_dky,
            'CON_CHO': max(0, con_cho),
            'REGISTERED': loptc.MALTC in already_registered,
        })
    
    if request.method == 'POST':
        maltc_id = request.POST.get('maltc_id')
        action = request.POST.get('action')
        
        try:
            loptc = LopTinChi.objects.get(MALTC=maltc_id)
            
            if action == 'register':
                # Kiểm tra xem còn chỗ không
                soluong_dky = loptc.soluong_dky()
                if soluong_dky < loptc.SOSVTOITHIEU:
                    dky, created = DangKy.objects.get_or_create(
                        MALTC=loptc,
                        MASV=sinhvien
                    )
                    if created or dky.HUYDANGKY:
                        dky.HUYDANGKY = False
                        dky.save()
                        messages.success(request, f'Đăng ký {loptc.MAMH.TENMH} thành công')
                        log_student_action(
                            history_collection,
                            request,
                            masv=sinhvien.MASV,
                            action="Đăng ký lớp tín chỉ",
                            details={
                                "MALTC": loptc.MALTC,
                                "TENMH": loptc.MAMH.TENMH
                            }
                        )
                    else:
                        messages.warning(request, 'Bạn đã đăng ký lớp này')
                else:
                    messages.error(request, 'Lớp này đã hết chỗ')
            
            elif action == 'unregister':
                dky = DangKy.objects.get(MALTC=loptc, MASV=sinhvien)
                dky.HUYDANGKY = True
                dky.save()
                messages.success(request, f'Hủy đăng ký {loptc.MAMH.TENMH} thành công')
        
        except Exception as e:
            messages.error(request, f'Lỗi: {str(e)}')
        
        return redirect('student_registration')
    
    context = {
        'sinhvien': sinhvien,
        'classes': classes
    }
    
    return render(request, 'academic/student/registration.html', context)


# ==================== Instructor Views ====================
from django.views.decorators.csrf import csrf_exempt
from django.contrib.auth.decorators import login_required
from django.shortcuts import get_object_or_404
from django.http import JsonResponse
from datetime import datetime
from bson import ObjectId
import os
@csrf_exempt
@login_required

@login_required
def delete_tailieu(request):
    if request.method == "POST":
        mongo_id = request.POST.get("mongo_id")
        if not mongo_id:
            return JsonResponse({"success": False, "error": "Thiếu thông tin file"})

        try:
            doc = TaiLieu.objects.get(MongoID=mongo_id)
            # Xóa file trên MinIO
            bucket_name, object_name = parse_minio_url(doc.FilePath)
            minio_client.remove_object(bucket_name, object_name)
            # Xóa bản ghi Mongo
            doc.delete()
            return JsonResponse({"success": True})
        except TaiLieu.DoesNotExist:
            return JsonResponse({"success": False, "error": "File không tồn tại"})

def upload_tailieu(request, maltc):
    """
    Upload PDF và video cho môn học/Lớp tín chỉ.
    """
    ltc = get_object_or_404(LopTinChi, pk=maltc)
    uploaded_files = TaiLieu.objects.filter(MALTC=str(ltc.MALTC)).order_by('-Timestamp')

    # Loại trùng theo (FileName, FileType)
    seen = set()
    unique_files = []
    for f in uploaded_files:
        key = (f.FileName, f.FileType)
        if key not in seen:
            unique_files.append(f)
            seen.add(key)

    if request.method == 'POST':
        try:
            mamh = request.POST.get('MAMH')
            pdf_files = request.FILES.getlist('pdf_files')
            video_files = request.FILES.getlist('video_files')
            # print(video_files)
            # return JsonResponse({'success': False, 'error': 'Debugging'})

            if not maltc or not mamh:
                messages.error(request, 'Thiếu dữ liệu bắt buộc')
                return render(request, "academic/instructor/upload_tailieu.html", {"ltc": ltc})

            uploaded_files = []

            # --- Upload PDF ---
            for f in pdf_files:
                mongo_id = str(ObjectId())
                upload_dir = f'media/tailieu/{mamh}/pdf/'
                os.makedirs(upload_dir, exist_ok=True)
                file_path = os.path.join(upload_dir, f.name)
                with open(file_path, 'wb+') as file_local:
                    for chunk in f.chunks():
                        file_local.write(chunk)

                # Upload MinIO
                bucket_name = "tailieu"
                if not minio_client.bucket_exists(bucket_name):
                    minio_client.make_bucket(bucket_name)
                object_name = f"{mamh}/pdf/{f.name}"
                minio_client.fput_object(bucket_name, object_name, file_path, content_type="application/pdf")

                # Lưu Mongo
                doc = TaiLieu(
                    MongoID=mongo_id,
                    MAMH=mamh,
                    MALTC=str(ltc.MALTC),
                    FileType="pdf",
                    FileName=f.name,
                    FilePath=f"minio://{bucket_name}/{object_name}",
                    Timestamp=datetime.utcnow()
                )
                doc.save()
                uploaded_files.append(doc.FileName)

            # --- Upload Video ---
            for v in video_files:
                mongo_id = str(ObjectId())
                upload_dir = f'media/tailieu/{mamh}/video/'
                os.makedirs(upload_dir, exist_ok=True)
                file_path = os.path.join(upload_dir, v.name)
                with open(file_path, 'wb+') as file_local:
                    for chunk in v.chunks():
                        file_local.write(chunk)

                bucket_name = "tailieu"
                object_name = f"{mamh}/video/{v.name}"
                minio_client.fput_object(bucket_name, object_name, file_path, content_type="video/mp4")

                doc = TaiLieu(
                    MongoID=mongo_id,
                    MAMH=mamh,
                    MALTC=str(ltc.MALTC),
                    FileType="video",
                    FileName=v.name,
                    FilePath=f"minio://{bucket_name}/{object_name}",
                    Timestamp=datetime.utcnow()
                )
                doc.save()
                uploaded_files.append(doc.FileName)

            messages.success(request, f"Upload thành công: {', '.join(uploaded_files)}")
            return render(request, "academic/instructor/upload_tailieu.html", {"ltc": ltc})

        except Exception as e:
            messages.error(request, f"Lỗi upload: {str(e)}")
            return render(request, "academic/instructor/upload_tailieu.html", {"ltc": ltc})

    # GET request
    return render(request, "academic/instructor/upload_tailieu.html", {
        "ltc": ltc,
        "uploaded_files": uploaded_files
    })

    


@login_required(login_url='login')
def instructor_dashboard(request):
    try:
        giangvien = request.user.giangvien
    except:
        return redirect('login')
    
    # Lấy số lớp dạy
    loptc_count = LopTinChi.objects.filter(MAGV=giangvien).count()
    
    # Lấy số sinh viên
    sv_count = DangKy.objects.filter(
        MALTC__MAGV=giangvien,
        HUYDANGKY=False
    ).values('MASV').distinct().count()
    
    # Lấy các lớp gần nhất
    recent_classes = LopTinChi.objects.filter(MAGV=giangvien).select_related(
        'MAMH'
    )[:5]
    
    context = {
        'giangvien': giangvien,
        'loptc_count': loptc_count,
        'sv_count': sv_count,
        'recent_classes': recent_classes
    }
    
    return render(request, 'academic/instructor/dashboard.html', context)


@login_required(login_url='login')
def instructor_grades(request):
    try:
        giangvien = request.user.giangvien
    except:
        return redirect('login')
    
    # Lấy các lớp của giảng viên
    loptc_list = LopTinChi.objects.filter(MAGV=giangvien).select_related('MAMH')
    
    classes_with_students = []
    for loptc in loptc_list:
        students = DangKy.objects.filter(
            MALTC=loptc,
            HUYDANGKY=False
        ).select_related('MASV')
        
        students_data = []
        for dky in students:
            diem, created = Diem.objects.get_or_create(
                MALTC=loptc,
                MASV=dky.MASV
            )
            students_data.append({
                'MASV': dky.MASV.MASV,
                'HOTEN': dky.MASV.hoten(),
                'DIEM_CC': diem.DIEM_CC or '',
                'DIEM_GK': diem.DIEM_GK or '',
                'DIEM_CK': diem.DIEM_CK or '',
                'DIEM_ID': diem.id if hasattr(diem, 'id') else '',
                'DIEM_CC_MongoID': diem.DIEM_CC_MongoID or '',
                'DIEM_GK_MongoID': diem.DIEM_GK_MongoID or '',
                'DIEM_CK_MongoID': diem.DIEM_CK_MongoID or '',
            })
        
        classes_with_students.append({
            'MALTC': loptc.MALTC,
            'TENMH': loptc.MAMH.TENMH,
            'students': students_data
        })
    
    if request.method == 'POST':
        data = json.loads(request.body)
        maltc_id = data.get('maltc_id')
        masv_id = data.get('masv_id')
        diem_cc = data.get('diem_cc')
        diem_gk = data.get('diem_gk')
        diem_ck = data.get('diem_ck')
        
        try:
            loptc = LopTinChi.objects.get(MALTC=maltc_id)
            sinhvien = SinhVien.objects.get(MASV=masv_id)
            
            diem, created = Diem.objects.get_or_create(
                MALTC=loptc,
                MASV=sinhvien
            )
            
            if diem_cc:
                diem.DIEM_CC = int(diem_cc)
            if diem_gk:
                diem.DIEM_GK = float(diem_gk)
            if diem_ck:
                diem.DIEM_CK = float(diem_ck)
            
            # Tính điểm tổng kết
            if diem.DIEM_CC and diem.DIEM_GK and diem.DIEM_CK:
                diem.DIEM_TK = (diem.DIEM_CC * 0.2 + diem.DIEM_GK * 0.3 + diem.DIEM_CK * 0.5)
            
            diem.save()
            return JsonResponse({'success': True})
        
        except Exception as e:
            return JsonResponse({'success': False, 'error': str(e)})
    
    context = {
        'giangvien': giangvien,
        'classes_with_students': classes_with_students
    }
    
    return render(request, 'academic/instructor/grades.html', context)


@login_required(login_url='login')
def instructor_file_upload(request, maltc_id):
    try:
        giangvien = request.user.giangvien
        loptc = get_object_or_404(LopTinChi, MALTC=maltc_id, MAGV=giangvien)
    except:
        return redirect('login')
    
    if request.method == 'POST':
        form = FileUploadForm(request.POST, request.FILES)
        if form.is_valid():
            file = request.FILES['file']
            description = form.cleaned_data['description']
            
            # Lưu vào MongoDB
            file_content = file.read()
            file_data = {
                'filename': file.name,
                'content_type': file.content_type,
                'size': file.size,
                'upload_date': datetime.now(),
                'description': description,
                'maltc': int(maltc_id),
                'type': 'scan_diem'
            }
            
            collection = db['TAILIEU_MONHOC']
            result = collection.insert_one(file_data)
            
            messages.success(request, 'Upload file thành công')
            return redirect('instructor_grades')
    else:
        form = FileUploadForm()
    
    context = {
        'loptc': loptc,
        'form': form
    }
    
    return render(request, 'academic/instructor/file_upload.html', context)


# ==================== Admin Views ====================

@login_required(login_url='login')
def admin_dashboard(request):
    if not request.user.is_staff:
        return redirect('login')
    
    sv_count = SinhVien.objects.count()
    gv_count = GiangVien.objects.count()
    loptc_count = LopTinChi.objects.count()
    monhoc_count = MonHoc.objects.count()
    
    context = {
        'sv_count': sv_count,
        'gv_count': gv_count,
        'loptc_count': loptc_count,
        'monhoc_count': monhoc_count
    }
    
    return render(request, 'academic/admin/dashboard.html', context)


@login_required(login_url='login')
def admin_students(request):
    if not request.user.is_staff:
        return redirect('login')
    
    search_query = request.GET.get('search', '')
    
    if search_query:
        students = SinhVien.objects.filter(
            Q(MASV__icontains=search_query) |
            Q(HO__icontains=search_query) |
            Q(TEN__icontains=search_query)
        ).select_related('MALOP')
    else:
        students = SinhVien.objects.select_related('MALOP')
    
    context = {
        'students': students,
        'search_query': search_query
    }
    
    return render(request, 'academic/admin/students.html', context)


@login_required(login_url='login')
def admin_instructors(request):
    if not request.user.is_staff:
        return redirect('login')
    
    search_query = request.GET.get('search', '')
    
    if search_query:
        instructors = GiangVien.objects.filter(
            Q(MAGV__icontains=search_query) |
            Q(HO__icontains=search_query) |
            Q(TEN__icontains=search_query)
        ).select_related('MAKHOA')
    else:
        instructors = GiangVien.objects.select_related('MAKHOA')
    
    context = {
        'instructors': instructors,
        'search_query': search_query
    }
    
    return render(request, 'academic/admin/instructors.html', context)


@login_required(login_url='login')
def admin_courses(request):
    if not request.user.is_staff:
        return redirect('login')
    
    search_query = request.GET.get('search', '')
    
    if search_query:
        courses = MonHoc.objects.filter(
            Q(MAMH__icontains=search_query) |
            Q(TENMH__icontains=search_query)
        ).select_related('MAKHOA')
    else:
        courses = MonHoc.objects.select_related('MAKHOA')
    
    context = {
        'courses': courses,
        'search_query': search_query
    }
    
    return render(request, 'academic/admin/courses.html', context)


def dashboard(request):
    if request.user.is_authenticated:
        if hasattr(request.user, 'sinhvien'):
            return redirect('student_dashboard')
        elif hasattr(request.user, 'giangvien'):
            return redirect('instructor_dashboard')
        elif request.user.is_staff:
            return redirect('admin_dashboard')
    return redirect('login')
