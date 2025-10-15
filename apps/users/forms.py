from django import forms
from .models import CustomUser as User
from django.contrib.auth.forms import UserCreationForm

class UserRegisterForm(UserCreationForm):
    email = forms.EmailField()
    



    class Meta:
        model = User
        fields = ["email"]