from django.urls import path
from . import views

urlpatterns = [
    # Auth
    path('', views.login_view, name='login'),
    path('login/', views.login_view, name='login'),
    path('logout/', views.logout_view, name='logout'),
    path('dashboard/', views.dashboard, name='dashboard'),
    
    # Student URLs
    path('student/dashboard/', views.student_dashboard, name='student_dashboard'),
    path('student/courses/', views.student_courses, name='student_courses'),
    path('student/grades/', views.student_grades, name='student_grades'),
    path('student/registration/', views.student_registration, name='student_registration'),
    path('grade/<int:maltc>/<str:masv>/', views.grade_detail, name='grade_detail'),
    path('courses/<str:mamh>/tailieu/', views.student_tailieu, name='student_tailieu'),
    path("logs/", views.activity_logs, name="activity_logs"),
    
    # Instructor URLs
    path('instructor/dashboard/', views.instructor_dashboard, name='instructor_dashboard'),
    path('instructor/grades/', views.instructor_grades, name='instructor_grades'),
    path('instructor/file-upload/<int:maltc_id>/', views.instructor_file_upload, name='instructor_file_upload'),
    path('instructor/upload_pdf/', views.upload_pdf, name='instructor_upload_pdf'),
    path('tailieu/<int:maltc>/upload/', views.upload_tailieu, name='upload_tailieu'),
    path('instructor/download_pdf/<str:mongo_id>/', views.download_pdf, name='download_pdf'),
    path('instructor/download_tailieu/<str:mongo_id>/', views.download_tailieu, name='download_tailieu'),
    path('instructor/delete_tailieu/', views.delete_tailieu, name='delete_tailieu'),
    
    # Admin URLs
    path('admin/dashboard/', views.admin_dashboard, name='admin_dashboard'),
    path('admin/students/', views.admin_students, name='admin_students'),
    path('admin/instructors/', views.admin_instructors, name='admin_instructors'),
    path('admin/courses/', views.admin_courses, name='admin_courses'),
]
