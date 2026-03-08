from django.db import models


class Job(models.Model):

    title = models.CharField(max_length=200)
    company = models.CharField(max_length=200)
    location = models.CharField(max_length=200)
    description = models.TextField()
    salary = models.CharField(max_length=100)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.title


class Applicant(models.Model):

    name = models.CharField(max_length=200)
    email = models.EmailField()
    phone = models.CharField(max_length=15)

    resume = models.FileField(upload_to='resumes/')

    job = models.ForeignKey(Job,on_delete=models.CASCADE)

    status = models.CharField(max_length=50,default="Applied")

    applied_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.name
    
class Applicant(models.Model):

    name = models.CharField(max_length=200)
    email = models.EmailField()
    phone = models.CharField(max_length=15)

    resume = models.FileField(upload_to='resumes/')

    job = models.ForeignKey(Job,on_delete=models.CASCADE)

    status = models.CharField(max_length=50,default="Applied")

    interview_date = models.DateField(null=True, blank=True)

    applied_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.name
