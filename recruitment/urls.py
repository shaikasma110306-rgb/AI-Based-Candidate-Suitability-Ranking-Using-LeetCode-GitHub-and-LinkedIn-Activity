from django.urls import path
from . import views

urlpatterns = [
    path('register/', views.register_candidate, name='register_candidate'),
    path('dashboard/', views.job_list, name='job_list'),
    path('dashboard/job/<int:job_id>/', views.job_dashboard, name='job_dashboard'),
    path('candidate/<int:candidate_id>/', views.candidate_detail, name='candidate_detail'),
]
