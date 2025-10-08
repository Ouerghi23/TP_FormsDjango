from django.urls import path
from . import views

urlpatterns = [
    path('', views.controleform1, name='form1'),
]
