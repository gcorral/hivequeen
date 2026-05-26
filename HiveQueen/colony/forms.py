'''
Created on 19 may. 2021

@author: user
'''

from django import forms
from django.core.exceptions import ValidationError
from django.utils.translation import gettext_lazy as _
import validators

from colony.models import Space

class AddClientForm(forms.Form):
    name = forms.CharField(help_text="Enter client name.")
    domain = forms.CharField(help_text="Enter domain name.")
   
    space = forms.ModelChoiceField(
        queryset=Space.objects.all(),
        required=False,
        help_text="Select client space."
    )

    inventory_number = forms.CharField(
        required=False,
        label="Número de inventario",
        help_text="Enter inventory number."
    )

    registration_date = forms.DateField(
        required=False,
        label="Fecha de alta",
        widget=forms.DateInput(attrs={'type': 'date'}),
        help_text="Fecha de alta del equipo."
    )

    description = forms.CharField(
        required=False,
        label="Descripción",
        widget=forms.Textarea,
        help_text="Enter client description."
    )

    def clean_domain(self):
        domain = self.cleaned_data['domain']
        
        # Check valid domain name
        if not validators.domain(domain):
            raise ValidationError(_('Invalid domain name'))
        
        return domain
