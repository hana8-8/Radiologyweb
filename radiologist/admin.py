from django.contrib import admin
from .models import (
    Radiologist,
    Machine,
    ScanRequest,
    Reserve,
    Report
)

@admin.register(Radiologist)
class RadiologistAdmin(admin.ModelAdmin):
    list_display = ('id', 'user', 'speciality')


@admin.register(Machine)
class MachineAdmin(admin.ModelAdmin):
    list_display = ('id', 'Mtype', 'Mstatus', 'radiologist')


@admin.register(ScanRequest)
class ScanRequestAdmin(admin.ModelAdmin):
    list_display = ('id', 'scan_type', 'doctor', 'patient', 'is_completed')
    list_filter = ('is_completed',)



@admin.register(Reserve)
class ReserveAdmin(admin.ModelAdmin):
    list_display = (
        'id',
        'scan_request',
        'machine',
        'radiologist',
        'start_time',
        'end_time',
    )


@admin.register(Report)
class ReportAdmin(admin.ModelAdmin):
    list_display = ('id', 'scan_request', 'radiologist', 'created_at')
