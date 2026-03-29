from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.core.paginator import Paginator
from accounts.models import Material, Supplier
from .models import SamplingPlan, NCM, WI


@login_required
def material_list(request):
    materials = Material.objects.all()
    paginator = Paginator(materials, 20)
    page = request.GET.get('page')
    materials = paginator.get_page(page)
    return render(request, 'parts/material_list.html', {'materials': materials})


@login_required
def material_create(request):
    if request.method == 'POST':
        code = request.POST.get('code')
        name = request.POST.get('name')
        spec = request.POST.get('spec')
        unit = request.POST.get('unit', 'PCS')
        category = request.POST.get('category')
        supplier_id = request.POST.get('supplier')
        is_exempt = request.POST.get('is_exempt') == 'on'

        Material.objects.create(
            code=code, name=name, spec=spec, unit=unit,
            category=category, supplier_id=supplier_id, is_exempt=is_exempt
        )
        messages.success(request, '物料创建成功')
        return redirect('parts:material_list')

    suppliers = Supplier.objects.filter(is_active=True)
    return render(request, 'parts/material_form.html', {'suppliers': suppliers})


@login_required
def material_detail(request, pk):
    material = get_object_or_404(Material, pk=pk)
    return render(request, 'parts/material_detail.html', {'material': material})


@login_required
def material_edit(request, pk):
    material = get_object_or_404(Material, pk=pk)
    if request.method == 'POST':
        material.name = request.POST.get('name')
        material.spec = request.POST.get('spec')
        material.unit = request.POST.get('unit')
        material.category = request.POST.get('category')
        material.supplier_id = request.POST.get('supplier')
        material.is_exempt = request.POST.get('is_exempt') == 'on'
        material.save()
        messages.success(request, '物料更新成功')
        return redirect('parts:material_detail', pk=material.id)

    suppliers = Supplier.objects.filter(is_active=True)
    return render(request, 'parts/material_form.html', {'material': material, 'suppliers': suppliers})


@login_required
def sampling_list(request):
    plans = SamplingPlan.objects.all()
    return render(request, 'parts/sampling_list.html', {'plans': plans})


@login_required
def sampling_create(request):
    if request.method == 'POST':
        material_id = request.POST.get('material')
        aql = request.POST.get('aql')
        level = request.POST.get('level')
        sample_size = request.POST.get('sample_size')
        accept_no = request.POST.get('accept_no')
        reject_no = request.POST.get('reject_no', 1)

        SamplingPlan.objects.create(
            material_id=material_id, aql=aql, level=level,
            sample_size=sample_size, accept_no=accept_no, reject_no=reject_no
        )
        messages.success(request, '抽样计划创建成功')
        return redirect('parts:sampling_list')

    materials = Material.objects.all()
    return render(request, 'parts/sampling_form.html', {'materials': materials})


@login_required
def ncm_list(request):
    ncms = NCM.objects.all().order_by('-created_at')
    return render(request, 'parts/ncm_list.html', {'ncms': ncms})


@login_required
def ncm_create(request):
    if request.method == 'POST':
        ncm_no = request.POST.get('ncm_no')
        material_id = request.POST.get('material')
        quantity = request.POST.get('quantity')
        defect_description = request.POST.get('defect_description')

        NCM.objects.create(
            ncm_no=ncm_no, material_id=material_id, quantity=quantity,
            defect_description=defect_description, created_by=request.user
        )
        messages.success(request, 'NCM创建成功')
        return redirect('parts:ncm_list')

    materials = Material.objects.all()
    return render(request, 'parts/ncm_form.html', {'materials': materials})


@login_required
def ncm_detail(request, pk):
    ncm = get_object_or_404(NCM, pk=pk)
    return render(request, 'parts/ncm_detail.html', {'ncm': ncm})


@login_required
def wi_list(request):
    wis = WI.objects.all().order_by('-created_at')
    return render(request, 'parts/wi_list.html', {'wis': wis})


@login_required
def wi_create(request):
    if request.method == 'POST':
        code = request.POST.get('code')
        title = request.POST.get('title')
        version = request.POST.get('version', '1.0')
        material_id = request.POST.get('material')
        content = request.POST.get('content')

        WI.objects.create(
            code=code, title=title, version=version,
            material_id=material_id, content=content,
            created_by=request.user
        )
        messages.success(request, 'WI创建成功')
        return redirect('parts:wi_list')

    materials = Material.objects.all()
    return render(request, 'parts/wi_form.html', {'materials': materials})


@login_required
def supplier_list(request):
    suppliers = Supplier.objects.all()
    return render(request, 'parts/supplier_list.html', {'suppliers': suppliers})


@login_required
def supplier_create(request):
    if request.method == 'POST':
        code = request.POST.get('code')
        name = request.POST.get('name')
        contact = request.POST.get('contact')
        phone = request.POST.get('phone')
        email = request.POST.get('email')
        address = request.POST.get('address')

        Supplier.objects.create(
            code=code, name=name, contact=contact,
            phone=phone, email=email, address=address
        )
        messages.success(request, '供应商创建成功')
        return redirect('parts:supplier_list')

    return render(request, 'parts/supplier_form.html')


@login_required
def supplier_edit(request, pk):
    supplier = get_object_or_404(Supplier, pk=pk)
    if request.method == 'POST':
        supplier.name = request.POST.get('name')
        supplier.contact = request.POST.get('contact')
        supplier.phone = request.POST.get('phone')
        supplier.email = request.POST.get('email')
        supplier.address = request.POST.get('address')
        supplier.save()
        messages.success(request, '供应商更新成功')
        return redirect('parts:supplier_list')

    return render(request, 'parts/supplier_form.html', {'supplier': supplier})
