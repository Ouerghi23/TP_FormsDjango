from django.http import HttpResponse
from django.shortcuts import render
from Form2.models import Contact
from Form2.forms import contactform2  # ✅ Import du formulaire

def controleform2(request):
    if request.method == 'POST':
        form = contactform2(request.POST)
        if form.is_valid():
            f = form.cleaned_data['firstname']
            l = form.cleaned_data['lastname']
            e = form.cleaned_data['Email']
            m = form.cleaned_data['msg']
            Contact.objects.create(firstname=f, lastname=l, Email=e, msg=m)
            return HttpResponse('<h2>Data has been submitted successfully!</h2>')
    else:
        form = contactform2()  # ✅ création du formulaire vide
    
    # ✅ Rendre le template avec le formulaire
    return render(request, "form2.html", {'mycontactform2': form})
