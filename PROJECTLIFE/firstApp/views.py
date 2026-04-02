from django.shortcuts import render

# Create your views here.


def home(request):
    context = {"data":"WELCOME TO MY HOME PAGE"}
    return render (request, 'firstApp/home.html', context)

def about(request):
    context = {"about":"WELCOME TO MY ABOUT PAGE"}
    return render (request, 'firstApp/about.html',context)
def contact(request):
    context = {"contact":"WELCOME TO MY CONTACT PAGE"}
    return render (request, 'firstApp/contact.html',context)




    