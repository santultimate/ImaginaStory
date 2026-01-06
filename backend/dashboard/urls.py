from django.urls import path
from . import views

urlpatterns = [
    path('kpi/', views.kpi_overview, name='kpi_overview'),
    path('users/', views.user_analytics, name='user_analytics'),
    path('stories/', views.story_analytics, name='story_analytics'),
]




