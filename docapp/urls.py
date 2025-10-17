from django.urls import path
from .views import *

urlpatterns = [
    path('login',loginpage,name='login'),
    path('staff',staff_user,name='staff'),
    path('register',register,name='register'),
    path('logout',logoutpage,name='logout'),
    path('home',home,name='home'),
    path('profile',profilepage,name='profile'),
    path('editpro',profiledit,name='editpro'),\
    path('addbook/<int:uid>',addbooking,name='bookdoc'),
    path('viewbook',booking_list),
    path('docs',doctorlist,name='docs'),
    path('app',appoinment,name='app'),
    path('accept/<int:bid>',accept,name='accept'),
    path('reject/<int:bid>',reject,name='reject'),
    path('patview',patientbook,name='patview')
]