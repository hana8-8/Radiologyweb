from django.urls import path
from . import views

urlpatterns = [
    path('', views.radiologist_dashboard, name='radiologist_dashboard'),

    path('machines/', views.machine_list, name='machine_list'),
    path('machines/update/<int:machine_id>/', views.update_machine, name='update_machine'),

    path('scan-requests/', views.scan_requests, name='scan_requests'),
    path('reserve/<int:request_id>/', views.reserve_scan, name='reserve_scan'),

    path('confirmed-scans/', views.confirmed_scans, name='confirmed_scans'),

    # ✅ ONE correct write report route
    path('report/<int:reservation_id>/', views.write_report, name='write_report'),
]