from django.db import models
from django.contrib.auth.models import AbstractUser

class User(AbstractUser):
    ROLE_CHOICES = (
        ('etudiant', 'Etudiant'),
        ('cep', 'CEP'),
        ('admin', 'Admin'),
    )
    role = models.CharField(max_length=20, choices=ROLE_CHOICES)
    has_voted = models.BooleanField(default=False)
    
    def __str__(self):
        return self.username
