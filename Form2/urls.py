from django.urls import path
from . import views

urlpatterns = [
    path('', views.controleform2, name='form2'),
]
