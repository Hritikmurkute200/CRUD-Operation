from django.shortcuts import render,redirect
from django.http import HttpResponse
from .models import*
from django.shortcuts import get_object_or_404
# Create your views here.
def home(request):
    return HttpResponse("hello everyone")
def first(request):
    return render(request,'day1.html')

def read(request):
    emp=Employee.objects.all()
    context={
        'emp_key':emp
    }
    return render(request,'read.html',context)
def create(request):
    if request.method=="POST":
        first_name=request.POST.get('ufirst_name')
        last_name=request.POST.get('ulast_name')
        phone_no=request.POST.get('uphone')
        age=request.POST.get('uage')
        emp=Employee(Ename=first_name,Elastname=last_name,Ephoneno=phone_no,Eage=age)
       
        emp.save()
        return redirect('read')

    return render(request,'create.html')


def update(request,id):
    emp=get_object_or_404(Employee,pk=id)
    if request.method=="POST":
      emp.Ename=request.POST.get('fname'),
      emp.Elastname=request.POST.get('lname')
      emp.Ephoneno=request.POST.get('phone')
      emp.Eage=request.POST.get('age')
      emp.save()
      return redirect('read')
    
    return render(request,'update.html',{'emp':emp})
def delete(request,id):
    emp=Employee.objects.get(pk=id)
    emp.delete()
    return redirect('read')


