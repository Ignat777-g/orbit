from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('portfolio/', views.portfolio, name='portfolio'),
    path('works/add/', views.add_work, name='add_work'),
    path('works/<int:pk>/delete/', views.delete_work, name='delete_work'),
    path('projects/add/', views.add_project, name='add_project'),
    path('projects/<int:pk>/delete/', views.delete_project, name='delete_project'),
]
