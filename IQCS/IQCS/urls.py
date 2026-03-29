from django.contrib import admin
from django.urls import path, include
from django.contrib.auth import views as auth_views

urlpatterns = [
    path('admin/', admin.site.urls),
    path('accounts/', include('accounts.urls')),
    path('dashboard/', include('dashboard.urls')),
    path('tasks/', include('tasks.urls')),
    path('inspection/', include('inspection.urls')),
    path('parts/', include('parts.urls')),
    path('measurement/', include('measurement.urls')),
]
