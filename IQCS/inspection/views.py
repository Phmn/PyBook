from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.http import JsonResponse, HttpResponse
from django.utils import timezone
from django.core.paginator import Paginator
from .models import InspectionReport, InspectionItem, SampleData
from tasks.models import InspectionTask
import json


@login_required
def report_list(request):
    reports = InspectionReport.objects.all().order_by('-created_at')
    paginator = Paginator(reports, 20)
    page = request.GET.get('page')
    reports = paginator.get_page(page)
    return render(request, 'inspection/report_list.html', {'reports': reports})


@login_required
def report_create(request, task_id):
    task = get_object_or_404(InspectionTask, pk=task_id)

    # 检查是否已有报告
    if hasattr(task, 'report'):
        return redirect('inspection:report_edit', task.report.id)

    if request.method == 'POST':
        report = InspectionReport.objects.create(
            task=task,
            inspector=request.user,
            start_time=timezone.now()
        )
        # 更新任务状态
        task.status = 'inspecting'
        task.inspection_start_time = timezone.now()
        task.save()
        messages.success(request, '检验报告创建成功')
        return redirect('inspection:report_detail', report.id)

    return render(request, 'inspection/report_form.html', {'task': task})


@login_required
def report_detail(request, pk):
    report = get_object_or_404(InspectionReport, pk=pk)
    items = report.items.all()
    return render(request, 'inspection/report_detail.html', {'report': report, 'items': items})


@login_required
def report_edit(request, pk):
    report = get_object_or_404(InspectionReport, pk=pk)

    if request.method == 'POST':
        # 添加检验项目
        name = request.POST.get('name')
        category = request.POST.get('category')
        standard = request.POST.get('standard')
        method = request.POST.get('method')
        sample_size = request.POST.get('sample_size', 0)

        if name:
            item = InspectionItem.objects.create(
                report=report,
                name=name,
                category=category,
                standard=standard,
                method=method,
                sample_size=sample_size
            )
            messages.success(request, f'检验项目 {name} 添加成功')

        # 更新结论
        report.conclusion = request.POST.get('conclusion', '')
        report.result = request.POST.get('result', 'pending')
        if report.result != 'pending' and not report.end_time:
            report.end_time = timezone.now()
            # 更新任务状态
            task = report.task
            task.status = 'completed'
            task.inspection_end_time = timezone.now()
            task.save()
        report.save()

    items = report.items.all()
    return render(request, 'inspection/report_form.html', {'report': report, 'items': items})


@login_required
def item_start(request, item_id):
    item = get_object_or_404(InspectionItem, pk=item_id)
    item.is_started = True
    item.start_time = timezone.now()
    item.save()
    return JsonResponse({'status': 'ok'})


@login_required
def item_complete(request, item_id):
    item = get_object_or_404(InspectionItem, pk=item_id)
    item.is_completed = True
    item.end_time = timezone.now()
    item.result = request.POST.get('result', 'pass')
    item.save()
    return JsonResponse({'status': 'ok'})


@login_required
def sample_data_ajax(request, item_id):
    item = get_object_or_404(InspectionItem, pk=item_id)

    if request.method == 'POST':
        data = json.loads(request.body)
        for sample in data.get('samples', []):
            SampleData.objects.create(
                item=item,
                sample_no=sample['sample_no'],
                value=sample['value'],
                is_defect=sample.get('is_defect', False)
            )

        # 计算统计数据
        samples = item.sample_data.all()
        if samples.exists():
            item.result = 'fail' if samples.filter(is_defect=True).exists() else 'pass'
            item.save()

        return JsonResponse({'status': 'ok'})

    samples = item.sample_data.all()
    data = [{
        'sample_no': s.sample_no,
        'value': float(s.value),
        'is_defect': s.is_defect
    } for s in samples]
    return JsonResponse({'samples': data})


@login_required
def report_export(request, pk):
    report = get_object_or_404(InspectionReport, pk=pk)
    data = {
        'task_no': report.task.task_no,
        'material': report.task.material.name,
        'supplier': report.task.supplier.name,
        'result': report.get_result_display(),
        'conclusion': report.conclusion,
        'items': []
    }
    for item in report.items.all():
        item_data = {
            'name': item.name,
            'category': item.get_category_display(),
            'standard': item.standard,
            'samples': []
        }
        for s in item.sample_data.all():
            item_data['samples'].append({
                'no': s.sample_no,
                'value': float(s.value),
                'is_defect': s.is_defect
            })
        data['items'].append(item_data)

    response = HttpResponse(json.dumps(data, ensure_ascii=False), content_type='application/json')
    response['Content-Disposition'] = f'attachment; filename="report_{report.task.task_no}.json"'
    return response
