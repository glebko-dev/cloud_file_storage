from django.shortcuts import render, redirect
from django.urls import reverse_lazy
from django.views.generic.edit import CreateView
from django.contrib.auth.views import LoginView, LogoutView

from .forms import SignupForm, SigninForm


class SignUpView(CreateView):
    form_class = SignupForm
    success_url = reverse_lazy('signin')
    template_name = 'signup.html'


class SignInView(LoginView):
    form_class = SigninForm
    success_url = reverse_lazy('index')
    template_name = 'signin.html'


def index(request):
    user = request.user

    if user and user.is_authenticated:
        return render(request, 'index.html')

    return redirect('signin')
