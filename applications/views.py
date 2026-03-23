from django.shortcuts import render, redirect
from django.contrib import messages
from .models import JobApplication

from django.contrib.auth.decorators import login_required
from .models import JobApplication

@login_required
def apply(request, id=None):
    job_title = "General Application"
    if id:
        job_title = f"Job ID {id}"

    if request.method == "POST":
        JobApplication.objects.create(
            user=request.user,  # ✅ KEY FIX
            full_name=request.POST.get("full_name"),
            email=request.POST.get("email"),
            phone=request.POST.get("phone"),
            position=request.POST.get("position"),
            resume=request.FILES.get("resume"),
            cover_letter=request.POST.get("cover_letter"),
        )
        return redirect("applications:my_applications")

    return render(request, "applications/apply.html", {
        "job_title": job_title
    })
from django.contrib.auth.decorators import login_required

@login_required
def my_applications(request):
    applications = JobApplication.objects.filter(
        user=request.user  # ✅ FILTER PER USER
    ).order_by("-applied_at")

    return render(request, "applications/my_applications.html", {
        "applications": applications
    })

from django.db.models import Count
from django.contrib.auth.decorators import login_required

@login_required
def dashboard(request):
    user_apps = JobApplication.objects.filter(user=request.user)

    total_applications = user_apps.count()
    pending_count = user_apps.filter(status="Pending").count()
    shortlisted_count = user_apps.filter(status="Shortlisted").count()
    rejected_count = user_apps.filter(status="Rejected").count()

    role_data = (
        user_apps.values("position")
        .annotate(count=Count("position"))
    )

    labels = [item["position"] for item in role_data]
    data = [item["count"] for item in role_data]

    recent_apps = user_apps.order_by("-applied_at")[:5]

    return render(request, "applications/dashboard.html", {
        "total_applications": total_applications,
        "pending_count": pending_count,
        "shortlisted_count": shortlisted_count,
        "rejected_count": rejected_count,
        "recent_apps": recent_apps,
        "labels": labels,
        "data": data
    })