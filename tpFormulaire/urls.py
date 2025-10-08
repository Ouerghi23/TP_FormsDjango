from django.contrib import admin
from django.urls import path,include


urlpatterns = [
    path('admin/', admin.site.urls),
    path('form1/',include('Form1.urls')),
    path('form2/',include('Form2.urls')),
    path('form3/',include('Form3.urls')),
]
