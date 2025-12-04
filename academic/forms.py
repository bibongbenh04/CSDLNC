from django import forms
from django.contrib.auth.models import User
from .models import *
from pymongo import MongoClient

class LoginForm(forms.Form):
    username = forms.CharField(
        max_length=100,
        widget=forms.TextInput(attrs={
            'class': 'form-control',
            'placeholder': 'Tên đăng nhập'
        })
    )
    password = forms.CharField(
        widget=forms.PasswordInput(attrs={
            'class': 'form-control',
            'placeholder': 'Mật khẩu'
        })
    )


class DiemForm(forms.ModelForm):
    class Meta:
        model = Diem
        fields = ['DIEM_CC', 'DIEM_GK', 'DIEM_CK']
        widgets = {
            'DIEM_CC': forms.NumberInput(attrs={'class': 'form-control', 'min': '0', 'max': '10'}),
            'DIEM_GK': forms.NumberInput(attrs={'class': 'form-control', 'min': '0', 'max': '10', 'step': '0.1'}),
            'DIEM_CK': forms.NumberInput(attrs={'class': 'form-control', 'min': '0', 'max': '10', 'step': '0.1'}),
        }


class FileUploadForm(forms.Form):
    file = forms.FileField(
        widget=forms.FileInput(attrs={
            'class': 'form-control',
            'accept': '.pdf,.jpg,.png,.jpeg'
        })
    )
    description = forms.CharField(
        max_length=255,
        required=False,
        widget=forms.TextInput(attrs={
            'class': 'form-control',
            'placeholder': 'Mô tả file'
        })
    )


class DangKyForm(forms.Form):
    def __init__(self, *args, **kwargs):
        self.sinhvien = kwargs.pop('sinhvien', None)
        super().__init__(*args, **kwargs)

    lop_tinchi = forms.ModelChoiceField(
        queryset=LopTinChi.objects.all(),
        widget=forms.Select(attrs={'class': 'form-control'}),
        label='Chọn lớp học'
    )
