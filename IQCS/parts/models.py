from django.db import models
from django.contrib.auth.models import User
from accounts.models import Material


class SamplingPlan(models.Model):
    """抽样计划"""
    LEVEL_CHOICES = [
        ('normal', '正常'),
        ('reduced', '放宽'),
        ('strict', '加严'),
    ]

    material = models.ForeignKey(Material, on_delete=models.CASCADE, related_name='sampling_plans')
    aql = models.DecimalField(max_digits=5, decimal_places=2, default=0.10)  # AQL值
    level = models.CharField(max_length=20, choices=LEVEL_CHOICES, default='normal')
    sample_size = models.IntegerField(default=0)  # 样本量
    accept_no = models.IntegerField(default=0)  # 接收数
    reject_no = models.IntegerField(default=1)  # 拒收数
    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return f"{self.material.code} - AQL:{self.aql}"


class NCM(models.Model):
    """不合格品管理"""
    STATUS_CHOICES = [
        ('open', '待处理'),
        ('processing', '处理中'),
        ('closed', '已关闭'),
    ]

    DISPOSITION_CHOICES = [
        ('return', '退货'),
        ('rework', '返工'),
        ('concession', '特采'),
        ('scrap', '报废'),
        ('pending', '待定'),
    ]

    ncm_no = models.CharField(max_length=50, unique=True)  # NCM单号
    material = models.ForeignKey(Material, on_delete=models.CASCADE, related_name='ncms')
    quantity = models.IntegerField(default=0)
    defect_description = models.TextField()  # 不良描述
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='open')
    disposition = models.CharField(max_length=20, choices=DISPOSITION_CHOICES, default='pending')
    disposition_qty = models.IntegerField(default=0)  # 处理数量
    disposition_by = models.ForeignKey(User, on_delete=models.SET_NULL, null=True, blank=True, related_name='ncm_dispositions')
    disposition_date = models.DateTimeField(null=True, blank=True)
    root_cause = models.TextField(blank=True)  # 根本原因
    corrective_action = models.TextField(blank=True)  # 纠正措施
    created_by = models.ForeignKey(User, on_delete=models.SET_NULL, null=True, related_name='ncms_created')
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return f"{self.ncm_no} - {self.material.code}"


class WI(models.Model):
    """作业指导书"""
    STATUS_CHOICES = [
        ('draft', '草稿'),
        ('pending', '待审批'),
        ('approved', '已批准'),
        ('obsolete', '已废弃'),
    ]

    code = models.CharField(max_length=50, unique=True)
    title = models.CharField(max_length=200)
    version = models.CharField(max_length=20, default='1.0')
    material = models.ForeignKey(Material, on_delete=models.CASCADE, related_name='wis')
    content = models.TextField()  # 内容
    attachments = models.FileField(upload_to='wi_attachments/', blank=True, null=True)
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='draft')
    created_by = models.ForeignKey(User, on_delete=models.SET_NULL, null=True, related_name='wis_created')
    approved_by = models.ForeignKey(User, on_delete=models.SET_NULL, null=True, blank=True, related_name='wis_approved')
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return f"{self.code} v{self.version}"
