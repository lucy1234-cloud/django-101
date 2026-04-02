from django.shortcuts import render

# Create your views here.
def dashboard(request):
    context = {'dashboardData': 'This is the dashboard page'}
    return render(request, 'dashboard.html', context)
def project(request):
    context = {'projectData': 'This is the project page'}
    return render(request, 'project.html', context)