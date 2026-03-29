from django.db import models
from django.contrib.auth.models import User
from tasks.models import InspectionTask


RESULT_CHOICES = [
    ('pass', '合格'),
    ('fail', '不合格'),
    ('pending', '待判定'),
]


class InspectionReport(models.Model):
    """检验报告"""
    task = models.OneToOneField(InspectionTask, on_delete=models.CASCADE, related_name='report')
    inspector = models.ForeignKey(User, on_delete=models.SET_NULL, null=True, related_name='inspection_reports')
    result = models.CharField(max_length=20, choices=RESULT_CHOICES, default='pending')
    conclusion = models.TextField(blank=True)  # 结论
    start_time = models.DateTimeField(null=True, blank=True)
    end_time = models.DateTimeField(null=True, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return f"报告 - {self.task.task_no}"


class InspectionItem(models.Model):
    """检验项目"""
    CATEGORY_CHOICES = [
        ('appearance', '外观'),
        ('dimension', '尺寸'),
        ('hardness', '硬度'),
        ('strength', '强度'),
        ('other', '其他'),
    ]

    report = models.ForeignKey(InspectionReport, on_delete=models.CASCADE, related_name='items')
    name = models.CharField(max_length=100)  # 项目名称
    category = models.CharField(max_length=20, choices=CATEGORY_CHOICES)
    standard = models.CharField(max_length=200, blank=True)  # 标准
    method = models.CharField(max_length=200, blank=True)  # 检验方法
    aql = models.DecimalField(max_digits=5, decimal_places=2, null=True, blank=True)  # AQL值
    sample_size = models.IntegerField(default=0)  # 样本量
    start_time = models.DateTimeField(null=True, blank=True)
    end_time = models.DateTimeField(null=True, blank=True)
    is_started = models.BooleanField(default=False)
    is_completed = models.BooleanField(default=False)
    result = models.CharField(max_length=20, choices=RESULT_CHOICES, default='pending')
    remarks = models.TextField(blank=True)

    def __str__(self):
        return f"{self.name} ({self.get_category_display()})"


class SampleData(models.Model):
    """样本数据"""
    item = models.ForeignKey(InspectionItem, on_delete=models.CASCADE, related_name='sample_data')
    sample_no = models.IntegerField()  # 样本序号
    value = models.DecimalField(max_digits=10, decimal_places=4)  # 测量值
    is_defect = models.BooleanField(default=False)  # 是否不良

    def __str__(self):
        return f"样本{self.sample_no}: {self.value}"
