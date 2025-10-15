from django.urls import path
from . import views
from django.contrib.auth import views as auth_views

urlpatterns = [
    path("register/", views.register, name="register"),
    path("login/",auth_views.LoginView.as_view(template_name = "users/login.html") , name="login"),
    path("logout/", auth_views.LogoutView.as_view(template_name='users/logout.html'), name="logout"),
    path('dashboard/', views.profile_dashboard, name='profile_dashboard'),
    # path("profile/<int:pk>/", views.ProfileView.as_view(), name ="profile_detail"),
]
