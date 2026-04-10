from django.shortcuts import render, redirect
from .models import NoiseReport

# ✅ HOME VIEW (IMPORTANT)
def home(request):
    reports = NoiseReport.objects.all()
    return render(request, 'home.html', {'reports': reports})

# ✅ ADD REPORT VIEW
def add_report(request):
    if request.method == "POST":
        location = request.POST['location']
        noise_level = request.POST['noise_level']
        description = request.POST['description']

        NoiseReport.objects.create(
            location=location,
            noise_level=noise_level,
            description=description
        )
        return redirect('home')

    return render(request, 'add_report.html')