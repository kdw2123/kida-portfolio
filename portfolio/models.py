# portfolio/models.py
from django.db import models
from django.contrib.auth.models import User
class About(models.Model):
    name = models.CharField(max_length=100)
    title = models.CharField(max_length=100)
    bio = models.TextField()
    profile_image = models.ImageField(upload_to='profile_images/', blank=True, null=True, )
    resume = models.FileField(upload_to='resumes/', blank=True, null=True)
    github = models.URLField(max_length=200, blank=True, null=True)
    linkedin = models.URLField(max_length=200, blank=True, null=True)

    class Meta:
        verbose_name_plural = "About (My Info)" 

    def __str__(self):
        return self.name

class Project(models.Model):
    


    owner = models.ForeignKey(About, on_delete=models.CASCADE, null=True, blank= True, related_name='projects')

    title = models.CharField(max_length=200)
    description = models.TextField()
    image = models.ImageField(upload_to='project_images/', blank=True, null=True)
    technologies = models.CharField(max_length=200, help_text="Comma-separated list of technologies")
    github_link = models.URLField(max_length=200, blank=True, null=True)
    live_link = models.URLField(max_length=200, blank=True, null=True)
    
    class Meta:
        ordering = ['title'] 

    def __str__(self):
        return self.title

class Skill(models.Model):
    
    
    owner = models.ForeignKey(About, on_delete=models.CASCADE, null = True, blank= True, related_name='skills')

    name = models.CharField(max_length=100)
    level = models.PositiveIntegerField(default=0, help_text="Proficiency level (0-100)")

    class Meta:
        ordering = ['name'] 

    def __str__(self):
        return self.name