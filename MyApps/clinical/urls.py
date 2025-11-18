from django.urls import path
from MyApps.clinical.views import home

urlpatterns = [
    path('inicio/', home, name= 'home'),
]