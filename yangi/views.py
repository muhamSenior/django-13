from django.shortcuts import render

# Create your views here.

def about_page(request):
    return render(request, 'about.html')


def contact_page(request):
    return render(request, 'contact.html')