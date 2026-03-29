from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.http import JsonResponse, HttpResponse
from django.core.paginator import Paginator
from django.db.models import Q
from .models import InspectionTask
from accounts.models import Material, Supplier
from django.utils import timezone
import json


@login_required
def task_list(request):
    tasks = InspectionTask.objects.all()

    # 筛选
    status = request.GET.get('status')
    supplier_id = request.GET.get('supplier')
    priority = request.GET.get('priority')
    search = request.GET.get('search')

    if status:
        tasks = tasks.filter(status=status)
    if supplier_id:
        tasks = tasks.filter(supplier_id=supplier_id)
    if priority:
        tasks = tasks.filter(priority=priority)
    if search:
        tasks = tasks.filter(
            Q(task_no__icontains=search) |
            Q(material__code__icontains=search) |
            Q(material__name__icontains=search)
        )

    # 分页
    paginator = Paginator(tasks, 20)
    page = request.GET.get('page')
    tasks = paginator.get_page(page)

    suppliers = Supplier.objects.filter(is_active=True)

    context = {
        'tasks': tasks,
        'suppliers': suppliers,
        'status_choices': InspectionTask.STATUS_CHOICES,
        'priority_choices': InspectionTask.PRIORITY_CHOICES,
    }
    return render(request, 'tasks/task_list.html', context)


@login_required
def task_create(request):
    if request.method == 'POST':
        task_no = request.POST.get('task_no')
        material_id = request.POST.get('material')
        supplier_id = request.POST.get('supplier')
        quantity = request.POST.get('quantity')
        batch_no = request.POST.get('batch_no')
        priority = request.POST.get('priority', 'normal')
        remarks = request.POST.get('remarks')

        task = InspectionTask.objects.create(
            task_no=task_no,
            material_id=material_id,
            supplier_id=supplier_id,
            quantity=quantity,
            batch_no=batch_no,
            priority=priority,
            remarks=remarks,
        )
        messages.success(request, f'任务 {task.task_no} 创建成功')
        return redirect('tasks:task_detail', pk=task.id)

    materials = Material.objects.all()
    suppliers = Supplier.objects.filter(is_active=True)
    return render(request, 'tasks/task_form.html', {
        'materials': materials,
        'suppliers': suppliers,
    })


@login_required
def task_detail(request, pk):
    task = get_object_or_404(InspectionTask, pk=pk)
    return render(request, 'tasks/task_detail.html', {'task': task})


@login_required
def task_edit(request, pk):
    task = get_object_or_404(InspectionTask, pk=pk)
    if request.method == 'POST':
        task.material_id = request.POST.get('material')
        task.supplier_id = request.POST.get('supplier')
        task.quantity = request.POST.get('quantity')
        task.batch_no = request.POST.get('batch_no')
        task.priority = request.POST.get('priority')
        task.remarks = request.POST.get('remarks')
        task.status = request.POST.get('status')
        task.save()
        messages.success(request, '任务更新成功')
        return redirect('tasks:task_detail', pk=task.id)

    materials = Material.objects.all()
    suppliers = Supplier.objects.filter(is_active=True)
    return render(request, 'tasks/task_form.html', {
        'task': task,
        'materials': materials,
        'suppliers': suppliers,
    })


@login_required
def task_delete(request, pk):
    task = get_object_or_404(InspectionTask, pk=pk)
    if request.method == 'POST':
        task.delete()
        messages.success(request, '任务删除成功')
        return redirect('tasks:task_list')
    return render(request, 'tasks/task_confirm_delete.html', {'task': task})


@login_required
def task_assign(request, pk):
    task = get_object_or_404(InspectionTask, pk=pk)
    if request.method == 'POST':
        from django.contrib.auth.models import User
        inspector_id = request.POST.get('inspector')
        if inspector_id:
            task.inspector_id = inspector_id
            if task.status == 'pending':
                task.status = 'sampling'
            task.save()
            messages.success(request, '任务分配成功')
        return redirect('tasks:task_detail', pk=task.id)

    from django.contrib.auth.models import User
    from accounts.models import UserProfile
    inspectors = User.objects.filter(profile__role='inspector')
    return render(request, 'tasks/task_assign.html', {
        'task': task,
        'inspectors': inspectors,
    })


@login_required
def task_import(request):
    if request.method == 'POST':
        # TODO: 实现Excel导入
        messages.info(request, '导入功能开发中')
        return redirect('tasks:task_list')
    return render(request, 'tasks/task_import.html')


@login_required
def task_export(request):
    tasks = InspectionTask.objects.all()
    data = []
    for task in tasks:
        data.append({
            'task_no': task.task_no,
            'material_code': task.material.code,
            'material_name': task.material.name,
            'supplier': task.supplier.name,
            'quantity': task.quantity,
            'batch_no': task.batch_no,
            'status': task.get_status_display(),
            'priority': task.get_priority_display(),
            'created_at': task.created_at.strftime('%Y-%m-%d %H:%M'),
        })

    response = HttpResponse(json.dumps(data, ensure_ascii=False), content_type='application/json')
    response['Content-Disposition'] = 'attachment; filename="tasks.json"'
    return response
