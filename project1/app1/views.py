from django.shortcuts import render


def home_view(request):
    return render(request, 'app1/home.html')
