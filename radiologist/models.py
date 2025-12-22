from django.db import models

# Create your models here.
#IDs are done in django by default
####Radiologist
class Radiologist (models.Model):
    fname=models.CharField(max_length=50)
    lname = models.CharField(max_length=50)
    Rspeciality = models.CharField(max_length=50)
    def __str__(self):
        return f"{self.fname} {self.lname}"

###Machine
class Machine(models.Model):
    Mtype =models.CharField(max_length=50)
    LastMaintenanceDate = models.DateField()
    MLocation=models.CharField(max_length=50)
    ###help me add foreign key of radiologist responsible for machine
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
    def __str__(self):
        return self.Mtype



###Scan
class Scan (models.Model):
    Access =models.CharField(max_length=50)
    Department = models.CharField(max_length=50)
    type = models.CharField(max_length=50)
    Date = models.DateField()
    time = models.TimeField()
    patientID = models.IntegerField()
    ###help me add foreign key of radiologist responsible for scan
    radiologist = models.ForeignKey(
        Radiologist,
        on_delete=models.CASCADE,
        related_name="scans"
    )
    ###help me add foreign key of machine responsible for scan
    machine = models.ForeignKey(
        Machine,
        on_delete=models.CASCADE,
        related_name="scans"
    )

###Reserve
class Reserve (models.Model):
    Stime = models.DateTimeField()
    Etime = models.DateTimeField()
    patientID = models.IntegerField()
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

###Report
###Report
class Report (models.Model):
    patientID = models.IntegerField()
    doctorID = models.IntegerField()
    #help me add radiologist id foreign key of the radiologist responsible for report
    radiologist = models.ForeignKey(
        Radiologist,
        on_delete=models.CASCADE,
        related_name="reports"
    )

    Access = models.CharField(max_length=50)
    report_text = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)




###FUNCTIONS

###When the doctor send the request
class Scanrequest (models.Model):
    doctorID = models.IntegerField()
    ScanType = models.CharField(max_length=50)
    patientID = models.IntegerField()
    requestDate = models.DateTimeField()
    ##after proceed
    is_completed = models.BooleanField(default=False)

###The radiologist then makes a reservation for patient based on doctor request
class Scansheduler (models.Model):
    ###help me add here machine foreign key
    machine = models.ForeignKey(
        Machine,
        on_delete=models.CASCADE,
        related_name="schedule"
    )

    date = models.DateTimeField()
    slot = models.TimeField()
    is_reserved = models.BooleanField(default=False)



