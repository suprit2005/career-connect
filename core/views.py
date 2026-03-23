from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from .models import Job   # ✅ Import Job model

def home(request):
    return render(request, "core/home.html")


@login_required(login_url="users:login")
def jobs(request):
    jobs_list = Job.objects.all().order_by("-created_at")  # ✅ Fetch from database
    return render(request, "core/jobs.html", {"jobs": jobs_list})

@login_required
def company_dashboard(request):
    if not request.user.profile.is_company:
        return redirect("core:home")

    company_jobs = Job.objects.filter(company=request.user)

    return render(request, "core/company_dashboard.html", {
        "company_jobs": company_jobs
    })

@login_required
def post_job(request):
    if not request.user.profile.is_company:
        return redirect("core:home")

    if request.method == "POST":
        Job.objects.create(
            company=request.user,
            title=request.POST.get("title"),
            description=request.POST.get("description"),
            location=request.POST.get("location")
        )
        return redirect("core:company_dashboard")

    return render(request, "core/post_job.html")