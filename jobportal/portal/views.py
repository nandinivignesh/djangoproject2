from django.shortcuts import render,redirect
from .models import Job,Applicant


def home(request):

    jobs = Job.objects.all()

    return render(request,'home.html',{
        'jobs':jobs
    })


def post_job(request):

    if request.method == "POST":

        title = request.POST.get("title")
        company = request.POST.get("company")
        location = request.POST.get("location")
        salary = request.POST.get("salary")
        description = request.POST.get("description")

        Job.objects.create(

            title=title,
            company=company,
            location=location,
            salary=salary,
            description=description

        )

        return redirect('/')

    return render(request,'post_job.html')


def apply_job(request,id):

    job = Job.objects.get(id=id)

    if request.method == "POST":

        name = request.POST.get("name")
        email = request.POST.get("email")
        phone = request.POST.get("phone")
        resume = request.FILES['resume']

        Applicant.objects.create(

            name=name,
            email=email,
            phone=phone,
            resume=resume,
            job=job

        )

        return redirect('/')

    return render(request,'apply_job.html',{
        'job':job
    })
def search(request):

    query = request.GET.get('q')

    jobs = Job.objects.filter(title__icontains=query)

    return render(request,'home.html',{
        'jobs':jobs
    })

def applications(request):

    applicants = Applicant.objects.all()

    return render(request,'applications.html',{
        'applicants': applicants
    })

def shortlist(request,id):

    applicant = Applicant.objects.get(id=id)

    applicant.status = "Shortlisted"
    applicant.save()

    return redirect('applications')

def schedule_interview(request,id):

    applicant = Applicant.objects.get(id=id)

    if request.method == "POST":

        date = request.POST.get("date")

        applicant.interview_date = date
        applicant.status = "Interview Scheduled"

        applicant.save()

        return redirect('applications')

    return render(request,'schedule_interview.html',{
        'applicant':applicant
    })