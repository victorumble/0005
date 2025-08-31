from django import forms

class FormularioBaseCelular(forms.Form):
    marca = forms.CharField(max_length=20)

class FormularioCrearCelular(FormularioBaseCelular):
    modelo = forms.CharField(max_length=20)
    precio = forms.IntegerField(required=False, min_value=0)
    imagen = forms.ImageField(required=False)
    

class FormularioBuscarCelular(FormularioBaseCelular):
    marca = forms.CharField(max_length=20, required=False)
    modelo = forms.CharField(max_length=20, required=False)