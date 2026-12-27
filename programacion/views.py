from django.shortcuts import render
from .models import Funcion

def funciones_economicas(request):
    funciones = Funcion.objects.filter(precio__lte=15, estado__icontains='activ').order_by('precio')
    context = {
        'titulo': 'Funciones Económicas (Menor o igual a S/ 15)',
        'funciones': funciones,
        'total': funciones.count(),
    }
    return render(request, 'programacion/funciones_list.html', context)

def funciones_premium(request):
    funciones = Funcion.objects.filter(precio__gt=15, estado__icontains='activ').order_by('-precio')
    context = {
        'titulo': 'Funciones Premium (Mayor a S/ 15)',
        'funciones': funciones,
        'total': funciones.count(),
    }
    return render(request, 'programacion/funciones_list.html', context)

def funciones_no_disponibles(request):
    funciones = Funcion.objects.exclude(estado__icontains='activ').order_by('fecha_hora')
    context = {
        'titulo': 'Funciones No Disponibles',
        'funciones': funciones,
        'total': funciones.count(),
    }
    return render(request, 'programacion/funciones_list.html', context)
