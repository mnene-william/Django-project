from django import forms
from .models import *
from django.contrib.auth.models import User
from django.contrib.auth.forms import UserCreationForm


class PetForm(forms.ModelForm):
    class Meta:
        model = Pet
        fields = ['name', 'description', 'pet_image']

