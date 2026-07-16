from django.contrib import admin
from django.contrib.auth.views import LogoutView
from django.urls import path

from main.views import SignUpView, SignInView, index


urlpatterns = [
    path('admin/', admin.site.urls, name='admin'),
    path('', index, name='index'),
    path('signup/', SignUpView.as_view(), name='signup'),
    path('signin/', SignInView.as_view(), name='signin'),
    path('logout/', LogoutView.as_view(), name='logout'),
]
