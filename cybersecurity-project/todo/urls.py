from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('add/', views.add, name='add'),
    path('complete/<int:id>/', views.complete, name='complete'),
    path('delete/<int:id>/', views.delete, name='delete'),
    path('register/', views.register, name='register'),
]