from django.urls import path
from . import views



urlpatterns = [
    path("", views.home, name = "home" ),
    path('project/<int:pk>/', views.project_detail_view, name = 'project_detail'),
    
]
