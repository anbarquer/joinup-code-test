# -*- coding: utf-8 -*-

from django.urls import path

from authentication import views

urlpatterns = [
    path('signup/', views.Signup.as_view(), name='signup'),
    path('profile/', views.Profile.as_view(), name='profile'),
]
