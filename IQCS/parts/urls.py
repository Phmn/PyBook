from django.urls import path
from . import views

app_name = 'parts'

urlpatterns = [
    path('materials/', views.material_list, name='material_list'),
    path('materials/create/', views.material_create, name='material_create'),
    path('materials/<int:pk>/', views.material_detail, name='material_detail'),
    path('materials/<int:pk>/edit/', views.material_edit, name='material_edit'),
    path('sampling/', views.sampling_list, name='sampling_list'),
    path('sampling/create/', views.sampling_create, name='sampling_create'),
    path('ncm/', views.ncm_list, name='ncm_list'),
    path('ncm/create/', views.ncm_create, name='ncm_create'),
    path('ncm/<int:pk>/', views.ncm_detail, name='ncm_detail'),
    path('wi/', views.wi_list, name='wi_list'),
    path('wi/create/', views.wi_create, name='wi_create'),
    path('suppliers/', views.supplier_list, name='supplier_list'),
    path('suppliers/create/', views.supplier_create, name='supplier_create'),
    path('suppliers/<int:pk>/edit/', views.supplier_edit, name='supplier_edit'),
]
