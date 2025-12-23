from django.db import models
from django.contrib.auth.models import User


# =========================
# RADIOLOGIST
# =========================
class Radiologist(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE)
    speciality = models.CharField(max_length=50)

    def _str_(self):
        return self.user.username


# =========================
# MACHINE
# =========================
class Machine(models.Model):
    Mtype = models.CharField(max_length=50)
    LastMaintenanceDate = models.DateField()
    MLocation = models.CharField(max_length=50)

    radiologist = models.ForeignKey(
        Radiologist,
        on_delete=models.CASCADE,
        related_name="machines"
    )

    Mstatus = models.CharField(
        max_length=20,
        choices=[
            ('working', 'Working'),
            ('not_working', 'Not Working'),
            ('out_of_service', 'Out of Service'),
        ]
    )

    comment = models.TextField(blank=True)

    def _str_(self):
        return self.Mtype


# =========================
# SCAN REQUEST (Doctor → Radiologist)
# =========================
class ScanRequest(models.Model):
    doctor = models.ForeignKey(
        'doctor.Doctor',
        on_delete=models.CASCADE,
        related_name='scan_requests'
    )
    patient = models.ForeignKey(
        'patient.Patient',
        on_delete=models.CASCADE,
        related_name='scan_requests'
    )

    scan_type = models.CharField(max_length=50)
    request_date = models.DateTimeField(auto_now_add=True)
    is_completed = models.BooleanField(default=False)

    def _str_(self):
        return f"{self.scan_type} - {self.patient.user.username}"


# =========================
# RESERVATION
# =========================
class Reserve(models.Model):
    scan_request = models.OneToOneField(
        ScanRequest,
        on_delete=models.CASCADE,
        related_name='reservation'
    )

    radiologist = models.ForeignKey(
        Radiologist,
        on_delete=models.CASCADE,
        related_name="reservations"
    )

    machine = models.ForeignKey(
        Machine,
        on_delete=models.CASCADE,
        related_name="reservations"
    )

    start_time = models.DateTimeField()
    end_time = models.DateTimeField()

    def _str_(self):
        return f"Reservation for {self.scan_request.patient.user.username}"


# =========================
# REPORT
# =========================
class Report(models.Model):
    scan_request = models.OneToOneField(
        ScanRequest,
        on_delete=models.CASCADE,
        related_name='report'
    )

    radiologist = models.ForeignKey(
        Radiologist,
        on_delete=models.CASCADE,
        related_name="reports"
    )

    report_text = models.TextField()
    scan_file = models.FileField(upload_to='scans/', blank=True, null=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def _str_(self):
        return f"Report for {self.scan_request.patient.user.username}"