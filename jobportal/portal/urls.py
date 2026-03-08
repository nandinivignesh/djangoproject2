from django.urls import path
from . import views

urlpatterns = [

path('',views.home,name='home'),

path('post-job/',views.post_job,name='post_job'),

path('apply/<int:id>/',views.apply_job,name='apply_job'),

path('search/',views.search,name='search'),

path('applications/', views.applications, name='applications'),

path('shortlist/<int:id>/',views.shortlist,name='shortlist'),

path('schedule/<int:id>/',views.schedule_interview,name='schedule_interview'),
]