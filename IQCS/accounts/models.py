from django.db import models
from django.contrib.auth.models import User


class UserProfile(models.Model):
    """用户扩展信息"""
    ROLE_CHOICES = [
        ('supervisor', '质量主管'),
        ('inspector', '检验员'),
        ('engineer', '质量工程师'),
        ('supplier_mgr', '供应商管理人员'),
    ]

    user = models.OneToOneField(User, on_delete=models.CASCADE, related_name='profile')
    role = models.CharField(max_length=20, choices=ROLE_CHOICES, default='inspector')
    phone = models.CharField(max_length=20, blank=True)
    department = models.CharField(max_length=100, blank=True)
    avatar = models.ImageField(upload_to='avatars/', blank=True, null=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return f"{self.user.username} - {self.get_role_display()}"


class Supplier(models.Model):
    """供应商"""
    code = models.CharField(max_length=50, unique=True)
    name = models.CharField(max_length=200)
    contact = models.CharField(max_length=100, blank=True)
    phone = models.CharField(max_length=20, blank=True)
    email = models.EmailField(blank=True)
    address = models.TextField(blank=True)
    score = models.DecimalField(max_digits=3, decimal_places=2, default=100.00)  # 供应商评分
    level = models.CharField(max_length=10, choices=[
        ('A', 'A级'),
        ('B', 'B级'),
        ('C', 'C级'),
    ], default='B')
    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return f"{self.code} - {self.name}"


class Material(models.Model):
    """物料"""
    code = models.CharField(max_length=50, unique=True)
    name = models.CharField(max_length=200)
    spec = models.CharField(max_length=200, blank=True)  # 规格
    unit = models.CharField(max_length=20, default='PCS')  # 单位
    category = models.CharField(max_length=100, blank=True)  # 类别
    supplier = models.ForeignKey(Supplier, on_delete=models.CASCADE, related_name='materials')
    is_exempt = models.BooleanField(default=False)  # 是否免检
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return f"{self.code} - {self.name}"
