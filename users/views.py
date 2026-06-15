from django.shortcuts import render, redirect

def login_view(request):

    if request.method == "POST":
        return redirect('dashboard')

    return render(request,'login.html')


def dashboard(request):
    return render(request,'dashboard.html')


def profile(request):
    return render(request,'profile.html')


def roadmap(request):
    return render(request,'roadmap.html')


def resume_analyzer(request):
    return render(request,'resume.html')

def home(request):
    return render(request, 'index.html')