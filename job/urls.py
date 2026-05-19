from django.urls import path
from job import views

urlpatterns = [
    path('', views.job_list, name='job_list'),
    path('job/<int:pk>/', views.job_detail, name='job_detail'),
    path('add/', views.add_job, name='add_job'),
    path('delete/<int:pk>/', views.delete_job, name='delete_job'),
    path('apply/<int:pk>/', views.job_details, name='job_details'),
]