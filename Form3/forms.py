from django import forms
from Form3.models import Contact  # ✅ Import du modèle Contact

class ContactForm3(forms.ModelForm):  # ✅ Convention : nom de classe en majuscule initiale
    class Meta:
        model = Contact
        fields = ('firstname', 'lastname', 'Email', 'msg')
