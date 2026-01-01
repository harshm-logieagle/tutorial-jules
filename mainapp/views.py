from django.shortcuts import render
from django.http import HttpResponse, JsonResponse
import datetime


def home(request):
    """
    This function handles the home page request.
    It renders the home.html template.
    """
    context = {
        'title': 'Home Page',
        'message': 'Welcome to our Django website!',
        'year': datetime.datetime.now().year,
    }
    return render(request, 'home.html', context)


def about(request):
    """
    About page view function.
    This displays information about the website.
    """
    context = {
        'title': 'About Us',
        'description': 'This is a simple Django project with lots of comments!',
    }
    return render(request, 'about.html', context)


def contact(request):
    """
    Contact page view.
    Shows contact information.
    """
    context = {
        'title': 'Contact Us',
        'email': 'contact@example.com',
        'phone': '+1234567890',
    }
    return render(request, 'contact.html', context)


def api_data(request):
    """
    API endpoint that returns some data.
    This is just for demonstration.
    """
    data = {
        'status': 'success',
        'message': 'This is API data',
        'timestamp': str(datetime.datetime.now()),
        'items': [
            {'id': 1, 'name': 'Item 1'},
            {'id': 2, 'name': 'Item 2'},
            {'id': 3, 'name': 'Item 3'},
        ]
    }
    return JsonResponse(data)
