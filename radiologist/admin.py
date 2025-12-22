from django.contrib import admin
from .models import (
    Radiologist,
    Machine,
    Scan,
    Reserve,
    Report,
    Scanrequest,
    Scansheduler
)

@admin.register(Radiologist)
class RadiologistAdmin(admin.ModelAdmin):
    list_display = ('id', 'fname', 'lname', 'Rspeciality')
    search_fields = ('fname', 'lname', 'Rspeciality')


@admin.register(Machine)
class MachineAdmin(admin.ModelAdmin):
    list_display = ('id', 'Mtype', 'MLocation', 'Mstatus', 'radiologist')
    list_filter = ('Mstatus', 'Mtype')
    search_fields = ('Mtype', 'MLocation')
    raw_id_fields = ('radiologist',)


@admin.register(Scan)
class ScanAdmin(admin.ModelAdmin):
    list_display = ('id', 'type', 'Date', 'time', 'radiologist', 'machine', 'patientID')
    list_filter = ('type', 'Date')
    search_fields = ('type', 'Department')
    raw_id_fields = ('radiologist', 'machine')


@admin.register(Reserve)
class ReserveAdmin(admin.ModelAdmin):
    list_display = ('id', 'Stime', 'Etime', 'machine', 'patientID', 'radiologist')
    list_filter = ('Stime',)
    raw_id_fields = ('machine', 'radiologist')


@admin.register(Report)
class ReportAdmin(admin.ModelAdmin):
    list_display = ('id', 'patientID', 'doctorID', 'radiologist', 'created_at')
    list_filter = ('created_at',)
    search_fields = ('patientID', 'doctorID')
    raw_id_fields = ('radiologist',)


@admin.register(Scanrequest)
class ScanRequestAdmin(admin.ModelAdmin):
    list_display = ('id', 'doctorID', 'ScanType', 'patientID', 'requestDate')
    list_filter = ('ScanType', 'requestDate')
    search_fields = ('ScanType', 'patientID', 'doctorID')


@admin.register(Scansheduler)
class ScanSchedulerAdmin(admin.ModelAdmin):
    list_display = ('id', 'machine', 'date', 'slot', 'is_reserved')
    list_filter = ('date', 'is_reserved')
    raw_id_fields = ('machine',)