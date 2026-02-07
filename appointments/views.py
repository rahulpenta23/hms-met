from django.shortcuts import render,redirect
from django.contrib.auth.models import User 
from django.contrib.auth import login, authenticate , logout
from django.contrib.auth.decorators import login_required
from django.contrib import messages 
from .models import Appointment
# Create your views here.
def signup_view(request):
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')

        if User.objects.filter(username=username).exists():
            messages.error(request,"Username already exists")
            return redirect('/signup')
        user = User.objects.create_user(
            username=username,
            password=password
        )
        login(request,user)
        return redirect("/dashboard")

    return render(request,"signup.html")

def login_view(request):
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')

        user = authenticate(
            request,
            username=username,
            password =password
        )
        if user:
            login(request,user)
            return redirect('/dashboard')
        else:
            messages.error(request,"Invalid credentials")
        return redirect("/dashboard")

    return render(request,"login.html")

def logout_view(request):
    logout(request)
    return redirect('/login')

@login_required
def dashboard_view(request):
    return render(request,"dashboard.html")

@login_required
def appointment_list(request):
    appointments = Appointment.objects.all()
    return render(request,"appointments/list.html",{"appointments": appointments})

@login_required
def appointment_create(request):
    if request.method == 'POST':
        Appointment.objects.create(
            patient_name=request.POST.get('patient_name'),
            doctor_name=request.POST.get('doctor_name'),
            appointment_time=request.POST.get('appointment_time')
        )
        return redirect('/appointments/')
    return render(request,'appointments/create.html')