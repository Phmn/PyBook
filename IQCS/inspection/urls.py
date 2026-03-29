from django.urls import path
from . import views

app_name = 'inspection'

urlpatterns = [
    path('', views.report_list, name='report_list'),
    path('create/<int:task_id>/', views.report_create, name='report_create'),
    path('<int:pk>/', views.report_detail, name='report_detail'),
    path('<int:pk>/edit/', views.report_edit, name='report_edit'),
    path('item/<int:item_id>/start/', views.item_start, name='item_start'),
    path('item/<int:item_id>/complete/', views.item_complete, name='item_complete'),
    path('item/<int:item_id>/data/', views.sample_data_ajax, name='sample_data_ajax'),
    path('export/<int:pk>/', views.report_export, name='report_export'),
]
