from django import forms
from django.contrib.auth.models import User
from django.contrib.auth.forms import UserCreationForm
from .models import Profile,Booking


class RegisterForm(UserCreationForm):
    class Meta:
        model = User
        fields = ['username','email']

class ProfileForm(forms.ModelForm):
    class Meta:
        model = Profile
        exclude = ['user']

class BookingForm(forms.ModelForm):
    class Meta:
        model = Booking
        fields = ['reason']