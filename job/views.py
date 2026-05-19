from django.shortcuts import render, get_object_or_404,redirect
from django.shortcuts import get_object_or_404, redirect
from job.models import Job
from django.contrib import messages

# Create your views here.
def job_list(request):
    query = request.GET.get('q')

    if query:
        jobs = Job.objects.filter(title__icontains=query)
    else:
        jobs = Job.objects.all()

    return render(request, 'job_list.html', {'jobs': jobs})


def job_detail(request, pk):
    job = get_object_or_404(Job, pk=pk)
    return render(request, 'job_details.html', {'job': job})


def add_job(request):
    if request.method == "POST":
        title = request.POST['title']
        company = request.POST['company']
        location = request.POST['location']
        description = request.POST['description']

        Job.objects.create(
            title=title,
            company=company,
            location=location,
            description=description
        )
        return redirect('job_list')

    return render(request, 'add_job.html')




def delete_job(request, pk):
    job = get_object_or_404(Job, id=pk)
    job.delete()
    return redirect('/')



from django.shortcuts import render, get_object_or_404
from .models import Job

def job_details(request, pk):
    job = get_object_or_404(Job, pk=pk)

    return render(request, 'job_details.html', {'job': job})