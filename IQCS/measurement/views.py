from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from accounts.models import Material
from .models import MeasurementOrder, MeasurementProject


@login_required
def order_list(request):
    orders = MeasurementOrder.objects.all().order_by('-created_at')
    return render(request, 'measurement/order_list.html', {'orders': orders})


@login_required
def order_create(request):
    if request.method == 'POST':
        order_no = request.POST.get('order_no')
        request_unit = request.POST.get('request_unit')
        material_id = request.POST.get('material')
        part_no = request.POST.get('part_no')
        quantity = request.POST.get('quantity', 1)
        purpose = request.POST.get('purpose')
        deadline = request.POST.get('deadline')
        remarks = request.POST.get('remarks')

        order = MeasurementOrder.objects.create(
            order_no=order_no, request_unit=request_unit, material_id=material_id,
            part_no=part_no, quantity=quantity, purpose=purpose,
            deadline=deadline, remarks=remarks, created_by=request.user
        )
        messages.success(request, f'委托单 {order_no} 创建成功')
        return redirect('measurement:order_detail', order.id)

    materials = Material.objects.all()
    return render(request, 'measurement/order_form.html', {'materials': materials})


@login_required
def order_detail(request, pk):
    order = get_object_or_404(MeasurementOrder, pk=pk)
    projects = order.projects.all()
    return render(request, 'measurement/order_detail.html', {'order': order, 'projects': projects})


@login_required
def order_edit(request, pk):
    order = get_object_or_404(MeasurementOrder, pk=pk)
    if request.method == 'POST':
        # 添加测量项目
        name = request.POST.get('project_name')
        if name:
            MeasurementProject.objects.create(
                order=order, name=name,
                spec=request.POST.get('project_spec', ''),
                tolerance=request.POST.get('project_tolerance', ''),
                method=request.POST.get('project_method', '')
            )

        # 更新状态
        new_status = request.POST.get('status')
        if new_status and new_status != order.status:
            order.status = new_status
            order.save()
            messages.success(request, '状态更新成功')

    materials = Material.objects.all()
    projects = order.projects.all()
    return render(request, 'measurement/order_form.html', {'order': order, 'materials': materials, 'projects': projects})
