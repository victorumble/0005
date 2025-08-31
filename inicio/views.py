from django.shortcuts import render, redirect
from django.http import HttpResponse
from inicio.models import Celular
from inicio.forms import FormularioCrearCelular, FormularioBuscarCelular
from django.views.generic.edit import DeleteView , UpdateView
from django.urls import reverse_lazy
from django.contrib.auth.decorators import login_required
from django.contrib.auth.mixins import LoginRequiredMixin

def inicio(request):
    return render(request, 'inicio.html')

@login_required
def crear_celular(request):
    print(request.POST)
    print("FILES:", request.FILES)
    
    if request.method == "POST":
        formulario = FormularioCrearCelular(request.POST, request.FILES)
        if formulario.is_valid():
            info = formulario.cleaned_data
            
            celular = Celular(marca=info.get('marca'), modelo=info.get('modelo'), imagen=info.get("imagen"), precio=info.get("precio"))
            celular.save()
            
            return redirect("listado_de_celular")
    else:
        formulario = FormularioCrearCelular()
    
    return render(request, 'crear_celular_v2.html', {'formulario': formulario})

def listado_de_celular(request):
    
    formulario = FormularioBuscarCelular(request.GET)
    if formulario.is_valid():
        marca_a_buscar = formulario.cleaned_data['marca']
        modelo_a_buscar = formulario.cleaned_data['modelo']
        celular_buscadas = Celular.objects.filter(marca__icontains=marca_a_buscar, modelo__icontains=modelo_a_buscar)
    
    return render(request, 'listado_de_celular.html', {'celular_buscadas': celular_buscadas, 'formulario': formulario})


def celular_detalle(request, id_celular):
    celular = Celular.objects.get(id=id_celular)
    return render(request, 'celular_detalle.html', {'celular': celular})

class CelularBorrar(LoginRequiredMixin, DeleteView):
    model = Celular
    template_name = "celular_borrar.html"
    success_url = reverse_lazy("listado_de_celular")


class CelularActualizar(LoginRequiredMixin, UpdateView):
    model = Celular
    template_name = "celular_actualizar.html"
    success_url = reverse_lazy("listado_de_celular")
    fields = "__all__"


def sobre_mi(request):
    return render(request, "sobre_mi.html")

@login_required
def editar_precio(request, id_celular):
    celular = Celular.objects.get(id=id_celular)
    
    if request.method == 'POST':
        nuevo_precio = request.POST.get('precio')
        if nuevo_precio:
            celular.precio = int(nuevo_precio)
            celular.save()
            return redirect('listado_de_celular')
    
    return render(request, 'editar_precio.html', {'celular': celular})