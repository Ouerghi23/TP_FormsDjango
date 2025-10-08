from django.urls import path
from . import views

urlpatterns = [
    path('', views.controleform3, name='form3'),
]
