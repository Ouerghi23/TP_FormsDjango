from django.http import HttpResponse
from django.shortcuts import render
from Form3.forms import ContactForm3


def controleform3(request):
    if request.method == 'POST':
        form = ContactForm3(request.POST)
        if form.is_valid():
            form.save()
            return HttpResponse('<h2>Data has been submitted</h2>')
    else:
        form = ContactForm3()
    
    return render(request, "form3.html", {'mycontactform3': form})
