from django import forms
from .models import Cliente

class ClienteForm(forms.ModelForm):
    class Meta:
        model = Cliente
        fields = ['nombre', 'email', 'telefono']
        widgets = {
            'nombre': forms.TextInput(attrs={'class': 'form-control bg-light rounded'}),
            'email': forms.EmailInput(attrs={'class': 'form-control bg-light rounded'}),
            'telefono': forms.TextInput(attrs={'class': 'form-control bg-light rounded'}),
        }
