# portfolio/views.py
from django.shortcuts import render, get_object_or_404
from .models import About, Project, Skill

def home(request):
    
    about = About.objects.first()

    
    if about:
        
        projects = about.projects.all()  
        skills = about.skills.all()      
    else:
        
        projects = []
        skills = []

    context = {
        'about': about,
        'projects': projects,
        'skills': skills,
    }

    return render(request, 'portfolio/home.html', context)


def project_detail_view(request, pk):
    
    project = get_object_or_404(Project, pk=pk)

    context = {
        'project': project,
    }
    return render(request, 'portfolio/project_detail.html', context)

