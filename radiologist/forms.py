from django import forms
from .models import Radiologist, Machine, ScanRequest, Report, Reserve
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
        model = ScanRequest
        fields = '__all__'

#report
class ReportForm(forms.ModelForm):
    class Meta:
        model = Report
        fields = ['report_text','scan_file']

#reserve
class ReserveForm(forms.ModelForm):
    class Meta:
        model = Reserve
        fields = '__all__'