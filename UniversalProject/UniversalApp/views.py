from django.shortcuts import render,get_object_or_404,redirect
from .models import Course
from django.http import HttpResponse
# Create your views here.
#Home page
def index(request):
    data=Course.objects.all()
    return render(request,'index.html',{'data':data})
#add course
def add_course(request):
    if request.method=="POST":
        course_name=request.POST.get('course_name')
        course_duration=request.POST.get('course_duration')
        course_fees=request.POST.get('course_fees')

        tempobj=Course(course_name=course_name,course_duration=course_duration,course_fees=course_fees)
        tempobj.save()
        return HttpResponse("saved successfully")

    return render(request,'addcourse.html')
#update
def update_data(request,id):
    course=get_object_or_404(Course,id=id)
    if request.method=="POST":
        course.course_name=request.POST.get('course_name')
        course.course_duration=request.POST.get('course_duration')
        course.course_fees=request.POST.get('course_fees')
        course.save()
        return redirect('read_data')
    return render(request,'update_course.html')
    
#delete
def delete_data(request,id):
    course = get_object_or_404(Course,id=id)
    course.delete()
    return redirect('read_data')
#admine read
def read_data(request):
    data=Course.objects.all()
    return render(request,'Course_read.html',{'data':data})
