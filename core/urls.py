from django.urls import path
from . import views

urlpatterns = [
    path('', views.landing, name='landing'),
    path('dashboard/', views.dashboard, name='dashboard'),
    path('pricing/', views.pricing, name='pricing'),
    path('locations/', views.location_select, name='location_select'),
    path('config/', views.config_download, name='config_download'),
    path('guide/', views.guide, name='guide'),
]
