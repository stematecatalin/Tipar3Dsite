from django.shortcuts import render
from django.http import HttpResponse
from django.contrib.auth import authenticate
from django.contrib import messages

def home(request):
    return render(request,"shop/home.html")


def signin(request):
    return render(request,"shop/sign-in.html")

