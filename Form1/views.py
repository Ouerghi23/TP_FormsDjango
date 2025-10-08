from django.shortcuts import render, redirect
from django.http import HttpResponse
from .models import Contact  

def controleform1(request):
    if request.method == 'POST':
        f = request.POST.get('firstname')
        l = request.POST.get('lastname')
        e = request.POST.get('email')
        m = request.POST.get('message')

        # Création de l'objet Contact
        Contact.objects.create(firstname=f, lastname=l, email=e, msg=m)
        return HttpResponse('<h2>Data has been submitted</h2>')
    
    # Si ce n’est pas un POST, afficher le formulaire
    return render(request, "form1.html")