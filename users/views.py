from django.contrib.auth.mixins import LoginRequiredMixin
from django.contrib.auth.views import LoginView, LogoutView
from django.urls import reverse_lazy
from django.views.generic import CreateView, DetailView, UpdateView

from .forms import (CustomUserCreationForm, UserAuthenticationForm,
                    UserProfileForm)
from .models import User


class RegisterView(CreateView):
    form_class = CustomUserCreationForm
    success_url = reverse_lazy("mailing:home")
    template_name = "users/register.html"


class UserLoginView(LoginView):
    form_class = UserAuthenticationForm
    success_url = reverse_lazy("mailing:home")
    template_name = "users/login.html"


class UserProfileView(LoginRequiredMixin, DetailView):
    model = User
    success_url = reverse_lazy("mailing:home")
    template_name = "users/profile.html"

    def get_object(self, queryset=None):
        return self.request.user


class UserProfileUpdateView(LoginRequiredMixin, UpdateView):
    model = User
    form_class = UserProfileForm
    success_url = reverse_lazy("users:profile")
    template_name = "users/profile_update.html"

    def get_object(self, queryset=None):
        return self.request.user


class UserLogoutView(LogoutView):
    next_page = reverse_lazy("mailing:home")
