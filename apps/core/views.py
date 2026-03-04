from django.shortcuts import render
from django.http import HttpRequest


def home_view(request: HttpRequest):
    """View for the home page"""
    return render(request, "core/home.html")
