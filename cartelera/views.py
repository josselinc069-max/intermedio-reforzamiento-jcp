from django.shortcuts import render
from django.db.models import Avg, Min, Max, Sum
from .models import Pelicula
from programacion.models import Funcion
from ventas.models import Entrada, SnackCompra

# Vista del Reforzamiento 01 (conservada)
def lista_cartelera(request):
    peliculas = Pelicula.objects.all()
    return render(request, 'cartelera/cartelera.html', {'peliculas': peliculas})

# Ejercicio 1: Películas por duración
def peliculas_por_duracion(request):
    cortas = Pelicula.objects.filter(duracion__lt=90).order_by('duracion')
    medias = Pelicula.objects.filter(duracion__gte=90, duracion__lte=120).order_by('duracion')
    largas = Pelicula.objects.filter(duracion__gt=120).order_by('duracion')

    context = {
        'cortas': cortas,
        'total_cortas': cortas.count(),
        'medias': medias,
        'total_medias': medias.count(),
        'largas': largas,
        'total_largas': largas.count(),
    }
    return render(request, 'cartelera/peliculas_por_duracion.html', context)

# Ejercicio 2: Estadísticas del cine
def cine_estadisticas(request):
    stats_peliculas = Pelicula.objects.aggregate(
        promedio=Avg('duracion'),
        minima=Min('duracion'),
        maxima=Max('duracion')
    )
    stats_funciones = Funcion.objects.aggregate(
        precio_promedio=Avg('precio')
    )
    total_snacks = SnackCompra.objects.aggregate(
        total_unidades=Sum('cantidad')
    )['total_unidades'] or 0

    context = {
        'total_peliculas': Pelicula.objects.count(),
        'duracion_promedio': round(stats_peliculas['promedio'] or 0, 2),
        'duracion_minima': stats_peliculas['minima'] or 0,
        'duracion_maxima': stats_peliculas['maxima'] or 0,
        'total_funciones': Funcion.objects.count(),
        'precio_promedio': round(stats_funciones['precio_promedio'] or 0, 2),
        'total_entradas': Entrada.objects.count(),
        'total_snacks': total_snacks,
    }
    return render(request, 'cartelera/cine_estadisticas.html', context)
