from django import forms
from .models import Radiologist, Machine, Scan, Report, Reserve
#radiologist
class RadiologistForm(forms.ModelForm):
    class Meta:
        model = Radiologist
        fields = '__all__'

#machine
class MachineForm(forms.ModelForm):
    class Meta:
        model = Machine
        fields = ['Mstatus', 'comment']

#scans
class ScanForm(forms.ModelForm):
    class Meta:
        model = Scan
        fields = '__all__'

#report
class ReportForm(forms.ModelForm):
    class Meta:
        model = Report
        fields = ['report_text']

#reserve
class ReserveForm(forms.ModelForm):
    class Meta:
        model = Reserve
        fields = '__all__'