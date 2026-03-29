from django.db import models
from django.contrib.auth.models import User
from accounts.models import Supplier, Material


class InspectionTask(models.Model):
    """检验任务"""
    STATUS_CHOICES = [
        ('pending', '待抽样'),
        ('sampling', '待检验'),
        ('inspecting', '检验中'),
        ('completed', '已完成'),
        ('exempt', '免检'),
    ]

    PRIORITY_CHOICES = [
        ('normal', '普通'),
        ('urgent', '紧急'),
        ('critical', '紧急'),
    ]

    task_no = models.CharField(max_length=50, unique=True)  # 任务号
    material = models.ForeignKey(Material, on_delete=models.CASCADE, related_name='tasks')
    supplier = models.ForeignKey(Supplier, on_delete=models.CASCADE, related_name='tasks')
    quantity = models.IntegerField(default=0)  # 数量
    batch_no = models.CharField(max_length=100, blank=True)  # 批号
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='pending')
    priority = models.CharField(max_length=20, choices=PRIORITY_CHOICES, default='normal')
    inspector = models.ForeignKey(User, on_delete=models.SET_NULL, null=True, blank=True, related_name='inspection_tasks')
    assigned_by = models.ForeignKey(User, on_delete=models.SET_NULL, null=True, blank=True, related_name='assigned_tasks')
    sampling_time = models.DateTimeField(null=True, blank=True)  # 抽样时间
    inspection_start_time = models.DateTimeField(null=True, blank=True)  # 开始检验时间
    inspection_end_time = models.DateTimeField(null=True, blank=True)  # 结束检验时间
    remarks = models.TextField(blank=True)  # 备注
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return f"{self.task_no} - {self.material.name}"

    class Meta:
        ordering = ['-created_at']
