from django.urls import path
from inicio.views import inicio, crear_celular, listado_de_celular, celular_detalle, CelularBorrar, CelularActualizar, editar_precio
from inicio import views

urlpatterns = [
    path('', inicio, name='inicio'),
    path("sobre-mi/", views.sobre_mi, name="sobre_mi"),
    path('celular/', listado_de_celular, name='listado_de_celular'),
    path('celular/crear/', crear_celular, name='crear_celular'),
    path('celular/<int:id_celular>/', celular_detalle, name='celular_detalle'),
    path('celular/<int:pk>/borrar/', CelularBorrar.as_view(), name='celular_borrar'),
    path('celular/<int:pk>/actualizar/', CelularActualizar.as_view(), name='celular_actualizar'),
    path('editar-precio/<int:id_celular>/', editar_precio, name='editar_precio'),
]