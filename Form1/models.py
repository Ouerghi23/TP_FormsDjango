from django.db import models

class Contact(models.Model):
    firstname = models.CharField(max_length=100)
    lastname = models.CharField(max_length=100)
    email = models.EmailField(max_length=150)
    msg = models.TextField()

    def __str__(self):
        return f"{self.firstname} {self.lastname}"
