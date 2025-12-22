from django.shortcuts import render, redirect, get_object_or_404
from .models import Machine, Scanrequest, Reserve, Report
from .forms import MachineForm, ReportForm
from .models import Machine, Scanrequest, Reserve, Radiologist

## radiologist main page
def radiologist_dashboard(request):
    requests = Scanrequest.objects.filter(is_completed=False)
    return render(request, 'radiologist/dashboard.html', {
        'requests': requests
    })

## machines page
def machine_list(request):
    machines = Machine.objects.all()
    return render(request, 'radiologist/machines.html', {
        'machines': machines
    })

## updating the machine status
def update_machine(request, machine_id):
    machine = get_object_or_404(Machine, pk=machine_id)

    if request.method == "POST":
        form = MachineForm(request.POST, instance=machine)
        if form.is_valid():
            form.save()
            return redirect('machine_list')
    else:
        form = MachineForm(instance=machine)

    return render(request, 'radiologist/update_machine.html', {
        'form': form,
        'machine': machine
    })

## doctor requests
def scan_requests(request):
    requests = Scanrequest.objects.filter(is_completed=False)
    return render(request, 'radiologist/scan_requests.html', {
        'requests': requests
    })

## patient slot reservation


def reserve_scan(request, request_id):
    scan_request = get_object_or_404(Scanrequest, pk=request_id)
    machines = Machine.objects.filter(Mstatus='working')

    if request.method == "POST":
        machine_id = request.POST['machine_id']
        start_time = request.POST['start_time']
        end_time = request.POST['end_time']

        # TEMP radiologist (until login system is ready)
        radiologist = Radiologist.objects.first()

        # CREATE reservation
        Reserve.objects.create(
            patientID=scan_request.patientID,
            Stime=start_time,
            Etime=end_time,
            machine_id=machine_id,
            radiologist=radiologist
        )

        # MARK request as completed
        scan_request.is_completed = True
        scan_request.save()

        return redirect('radiologist_dashboard')

    return render(request, 'radiologist/reserve_scan.html', {
        'scan_request': scan_request,
        'machines': machines
    })



## reports
def write_report(request, scan_id):
    if request.method == "POST":
        form = ReportForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('radiologist_dashboard')
    else:
        form = ReportForm()

    return render(request, 'radiologist/write_report.html', {
        'form': form
    })

### the page of all confirmed scans
def confirmed_scans(request):
    reservations = Reserve.objects.all()

    return render(request, 'radiologist/confirmed_scans.html', {
        'reservations': reservations
    })
