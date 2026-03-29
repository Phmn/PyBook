from django.db import models
from django.contrib.auth.models import User
from accounts.models import Material


class MeasurementOrder(models.Model):
    """委托测量单"""
    STATUS_CHOICES = [
        ('draft', '草稿'),
        ('submitted', '已提交'),
        ('processing', '处理中'),
        ('completed', '已完成'),
        ('cancelled', '已取消'),
    ]

    order_no = models.CharField(max_length=50, unique=True)  # 委托单号
    request_unit = models.CharField(max_length=100)  # 委托单位
    material = models.ForeignKey(Material, on_delete=models.CASCADE, related_name='measurement_orders')
    part_no = models.CharField(max_length=100, blank=True)  # 件号
    quantity = models.IntegerField(default=1)
    purpose = models.CharField(max_length=200, blank=True)  # 测量目的
    deadline = models.DateField(null=True, blank=True)  # 要求完成日期
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='draft')
    remarks = models.TextField(blank=True)
    created_by = models.ForeignKey(User, on_delete=models.SET_NULL, null=True, related_name='measurement_orders')
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return f"{self.order_no} - {self.material.code}"


class MeasurementProject(models.Model):
    """测量项目"""
    order = models.ForeignKey(MeasurementOrder, on_delete=models.CASCADE, related_name='projects')
    name = models.CharField(max_length=100)  # 项目名称
    spec = models.CharField(max_length=200, blank=True)  # 规格
    tolerance = models.CharField(max_length=100, blank=True)  # 公差
    method = models.CharField(max_length=200, blank=True)  # 测量方法
    result = models.CharField(max_length=50, blank=True)  # 测量结果
    is_completed = models.BooleanField(default=False)

    def __str__(self):
        return f"{self.order.order_no} - {self.name}"
