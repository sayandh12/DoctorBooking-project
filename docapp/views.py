from django.shortcuts import render,redirect
from django.contrib.auth import authenticate,login,logout
from .forms import RegisterForm,ProfileForm,BookingForm
from django.contrib import messages
from .models import Profile,Booking
from django.http import HttpResponse

from django.contrib.auth.decorators import login_required
from django.contrib.auth.models import User

from django.conf import settings
from django.core.mail import send_mail

# Create your views here.

def loginpage(request):
    if request.method == 'POST':
        usern = request.POST.get('username')
        passw = request.POST.get('password')
        # print(usern,passw)

        user = authenticate(request,username=usern,password=passw)
        if user:
            login(request,user)
            
            if user.is_superuser:
                return render(request,'admin.html')
            elif user.is_staff:
                return redirect(staff_user)
            else:
                # messages.success(request,'user authenticated successfully')
                return redirect(home)
        else:
            print("No such user")
    return render(request,'login.html')

def staff_user(request):
    return render(request,'staff.html')

def register(request):
    if request.method == 'POST':
        form = RegisterForm(request.POST)
        if form.is_valid():
            a = form.save()
            Profile.objects.create(user = a)
            send_mail(f'Welcome {a.username}','Hello Welcome to our website', settings.EMAIL_HOST_USER, [a.email])
            return redirect(loginpage)
    else:
        form = RegisterForm()
    return render(request,'register.html',{'form':form})

def logoutpage(request):
    logout(request)
    # messages.error(request,'user logged out')
    return redirect(home)

def home(request):
    return render(request,'home.html')

def profilepage(request):
    usr = request.user
    pro = Profile.objects.get(user = usr)
    return render(request,'profile.html',{'pro':pro})

def profiledit(request):
    pro = Profile.objects.get(user = request.user)

    if request.method == 'POST':
        form = ProfileForm(request.POST,instance=pro)
        if form.is_valid():
            form.save()
            return redirect(profilepage)
    else:
        form = ProfileForm(instance=pro)
    return render(request,'editpro.html',{'form':form})


@login_required
def addbooking(request,uid):
    doc = User.objects.get(id = uid)
    if not request.user.is_superuser and not request.user.is_staff:

        if request.method == 'POST':
            form = BookingForm(request.POST)

            if form.is_valid():
                a = form.save(commit=False)
                a.user = request.user
                a.doctor = doc
                a.save()
                return render(request,'booking_success.html')
        else:
            
            form = BookingForm()
        return render(request,'addbook.html',{'form':form})

    else:
        return HttpResponse('Not Authorised')
    
@login_required
def booking_list(request):
     if request.user.is_staff:
        return render(request,'book_list.html')
     else:
        return render(request,'error.html')
     
def doctorlist(request):
    doctors = User.objects.filter(is_staff=True,is_superuser=False)
    return render(request,'doctor.html',{'doc':doctors})

    
def appoinment(request):
    if request.user.is_staff:
        app = Booking.objects.filter(doctor = request.user, bookingstatus = 'pending')
        print(app)
        return render(request,'appoinment.html',{'app':app})
    else:
        return render(request,'error.html')

def accept(request,bid):
    book = Booking.objects.get(id = bid)
    book.bookingstatus = 'approved'
    book.save()
    send_mail(f'Dear {book.user.username}',f'Your appointment with Dr.{book.doctor} has been accepted.', settings.EMAIL_HOST_USER, [book.user.email])
    return redirect(appoinment)

def reject(request,bid):
    book = Booking.objects.get(id = bid)
    book.bookingstatus = 'rejected'
    book.save()
    send_mail(f'Dear {book.user.username}',f'Your appointment with Dr.{book.doctor} has been rejected.', settings.EMAIL_HOST_USER, [book.user.email])
    return redirect(appoinment)

def patientbook(request):
    book = Booking.objects.filter(user = request.user)
    return render(request,'patview.html',{'book':book})