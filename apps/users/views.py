from django.shortcuts import render, redirect
from django.contrib import messages
from .forms import UserRegisterForm
from django.views.generic import DetailView
from .models import CustomUser
from django.contrib.auth.decorators import login_required
# Create your views here.






def register(request):
    if request.method == 'POST':
        form = UserRegisterForm(request.POST)
        if form.is_valid():
            form.save() 
            username = form.cleaned_data.get('username')
            messages.success(request, f'Account created for {username}! You are now able to log in.')
            return redirect('login')
    else:
        form = UserRegisterForm()
    return render(request, 'users/register.html', {'form': form})


class ProfileView(DetailView):
    model = CustomUser
    template_name = "profile.html"
    context_object_name = "user_profile"


@login_required
def profile_dashboard(request):
    context = {
        'user_profile': request.user,
    }
    return render(request, 'users/profile_dashboard.html', context)