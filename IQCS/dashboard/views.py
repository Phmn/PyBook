from django.shortcuts import render
from django.db import models
from django.db.models import Count, Avg
from django.contrib.auth.decorators import login_required
from tasks.models import InspectionTask
from inspection.models import InspectionReport
from accounts.models import Supplier
from django.utils import timezone
from datetime import timedelta


@login_required
def dashboard(request):
    # 任务统计
    task_stats = InspectionTask.objects.aggregate(
        pending=Count('id', filter=models.Q(status='pending')),
        sampling=Count('id', filter=models.Q(status='sampling')),
        inspecting=Count('id', filter=models.Q(status='inspecting')),
        completed=Count('id', filter=models.Q(status='completed')),
    )

    # 计算免检比例
    total_tasks = InspectionTask.objects.count()
    exempt_tasks = InspectionTask.objects.filter(status='exempt').count()
    exempt_ratio = (exempt_tasks / total_tasks * 100) if total_tasks > 0 else 0

    # KPI指标
    today = timezone.now().date()
    week_ago = today - timedelta(days=7)

    # 本周完成任务数
    completed_this_week = InspectionTask.objects.filter(
        status='completed',
        updated_at__date__gte=week_ago
    ).count()

    # 待处理任务
    pending_tasks = InspectionTask.objects.filter(
        status__in=['pending', 'sampling', 'inspecting']
    ).order_by('-priority', '-created_at')[:5]

    # 紧急任务数量
    urgent_count = InspectionTask.objects.filter(
        status__in=['pending', 'sampling', 'inspecting'],
        priority__in=['urgent', 'critical']
    ).count()

    # 供应商评分
    suppliers = Supplier.objects.filter(is_active=True).order_by('-score')[:5]

    # 检验报告统计
    report_stats = InspectionReport.objects.aggregate(
        total=Count('id'),
        pass_count=Count('id', filter=models.Q(result='pass')),
        fail_count=Count('id', filter=models.Q(result='fail')),
    )

    context = {
        'task_stats': task_stats,
        'exempt_ratio': round(exempt_ratio, 1),
        'completed_this_week': completed_this_week,
        'pending_tasks': pending_tasks,
        'urgent_count': urgent_count,
        'suppliers': suppliers,
        'report_stats': report_stats,
        'total_tasks': total_tasks,
    }
    return render(request, 'dashboard/dashboard.html', context)
