from django.shortcuts import render, redirect, get_object_or_404
from .models import Machine, ScanRequest, Reserve, Report
from .forms import MachineForm, ReportForm
from .models import Machine, ScanRequest, Reserve, Radiologist , Report

## radiologist main page
def radiologist_dashboard(request):
    requests = ScanRequest.objects.filter(is_completed=False)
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
    requests = ScanRequest.objects.filter(is_completed=False)
    return render(request, 'radiologist/scan_requests.html', {
        'requests': requests
    })

## patient slot reservation


def reserve_scan(request, request_id):
    scan_request = get_object_or_404(ScanRequest, pk=request_id)
    machines = Machine.objects.filter(Mstatus='working')

    if request.method == "POST":
        machine_id = request.POST['machine_id']
        start_time = request.POST['start_time']
        end_time = request.POST['end_time']

        # TEMP radiologist (until login system)
        radiologist = Radiologist.objects.first()
        machine = get_object_or_404(Machine, pk=machine_id)

        # CREATE reservation (CORRECT)
        Reserve.objects.create(
            scan_request=scan_request,
            radiologist=radiologist,
            machine=machine,
            start_time=start_time,
            end_time=end_time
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


#### writing report
def write_report(request, reservation_id):
    # 1️⃣ Get reservation
    reservation = get_object_or_404(Reserve, id=reservation_id)

    # 2️⃣ Get related scan request
    scan_request = reservation.scan_request

    # 3️⃣ Handle form submission
    if request.method == 'POST':
        form = ReportForm(request.POST, request.FILES)
        if form.is_valid():
            report = form.save(commit=False)
            report.scan_request = scan_request
            report.radiologist = request.user.radiologist
            report.save()

            # 4️⃣ Mark scan as completed
            scan_request.is_completed = True
            scan_request.save()

            return redirect('confirmed_scans')

    else:
        form = ReportForm()

    # 5️⃣ Render page
    return render(request, 'radiologist/write_report.html', {
        'form': form,
        'reservation': reservation,
        'scan_request': scan_request
    })