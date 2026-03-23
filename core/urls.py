from django.urls import path
from . import views

app_name = "core"

urlpatterns = [
    path('', views.home, name='home'),
    path('jobs/', views.jobs, name='jobs'),
    path("company-dashboard/", views.company_dashboard, name="company_dashboard"),
    path("post-job/", views.post_job, name="post_job"),
]
