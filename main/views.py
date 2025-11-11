from django.shortcuts import render
from django.core.mail import send_mail
from django.conf import settings

def home(request):
    return render(request, 'main/home.html')

def about(request):
    return render(request, 'main/about.html')

# def projects(request):
#     return render(request, 'main/projects.html')
from django.shortcuts import render
from .models import Project

def projects(request):
    projects = Project.objects.all()
    return render(request, 'main/projects.html', {'projects': projects})


def contact(request):
    if request.method == "POST":
        name = request.POST.get('name')
        email = request.POST.get('email')
        message = request.POST.get('message')

        subject = f"New Contact Message from {name}"
        body = f"""
        You have received a new message from your portfolio contact form:

        Name: {name}
        Email: {email}

        Message:
        {message}
        """

        try:
            send_mail(
                subject,
                body,
                settings.EMAIL_HOST_USER,               # sender (from your settings)
                ['harisharri143@gmail.com'],            # receiver (your Gmail)
                fail_silently=False,
            )
            # Send success flag to template
            return render(request, 'main/contact.html', {'success': True})
        except Exception as e:
            print("Email sending failed:", e)
            # Send error flag to template
            return render(request, 'main/contact.html', {'error': True})

    # For GET request
    return render(request, 'main/contact.html')
