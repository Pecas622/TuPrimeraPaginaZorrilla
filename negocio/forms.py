from django import forms
from .models import Categoria
class CategoriaForm(forms.Form):
    nombre = forms.CharField(max_length=100)

class ProductoForm(forms.Form):
    nombre = forms.CharField(max_length=100)
    precio = forms.FloatField()
    descripcion = forms.CharField(widget=forms.Textarea)
    categoria = forms.ModelChoiceField(queryset=Categoria.objects.all())

class ClienteForm(forms.Form):
    nombre = forms.CharField(max_length=100)
    email = forms.EmailField()

class BuscarProductoForm(forms.Form):
    nombre = forms.CharField(max_length=100)