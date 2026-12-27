from django.shortcuts import render
from django.db.models import Avg, Min, Max, Sum
from django.urls import reverse_lazy
from django.views.generic import ListView, DetailView, CreateView, UpdateView, DeleteView
from django import forms
from .models import Pelicula
from programacion.models import Funcion
from ventas.models import Entrada, SnackCompra

# Vista del Reforzamiento 01 (conservada)
def lista_cartelera(request):
    peliculas = Pelicula.objects.all()
    return render(request, 'cartelera/cartelera.html', {'peliculas': peliculas})

# Reforzamiento 02 - Ejercicio 1: Películas por duración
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

# Reforzamiento 02 - Ejercicio 2: Estadísticas del cine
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

# --- REFORZAMIENTO 03: Formulario y CBV para Película ---

class PeliculaForm(forms.ModelForm):
    class Meta:
        model = Pelicula
        fields = ['titulo', 'genero', 'duracion', 'clasificacion']
        labels = {
            'titulo': 'Título de la película',
            'genero': 'Género',
            'duracion': 'Duración (minutos)',
            'clasificacion': 'Clasificación',
        }
        widgets = {
            'titulo': forms.TextInput(attrs={'class': 'form-control'}),
            'genero': forms.TextInput(attrs={'class': 'form-control'}),
            'duracion': forms.NumberInput(attrs={'class': 'form-control', 'min': 1}),
            'clasificacion': forms.TextInput(attrs={'class': 'form-control'}),
        }

# 1. Listado y búsqueda de películas (ListView)
class PeliculaListView(ListView):
    model = Pelicula
    template_name = 'cartelera/pelicula_list.html'
    context_object_name = 'peliculas'

    def get_queryset(self):
        queryset = Pelicula.objects.all().order_by('titulo')
        q = self.request.GET.get('q', '').strip()
        if q:
            queryset = queryset.filter(titulo__icontains=q)
        return queryset

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['q'] = self.request.GET.get('q', '').strip()
        context['total'] = self.object_list.count()
        return context

# 2. Mantenimiento de películas (CRUD con CBV)
class PeliculaDetailView(DetailView):
    model = Pelicula
    template_name = 'cartelera/pelicula_detail.html'
    context_object_name = 'pelicula'

class PeliculaCreateView(CreateView):
    model = Pelicula
    form_class = PeliculaForm
    template_name = 'cartelera/pelicula_form.html'
    success_url = reverse_lazy('pelicula_list')

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['titulo_pagina'] = 'Registrar película'
        return context

class PeliculaUpdateView(UpdateView):
    model = Pelicula
    form_class = PeliculaForm
    template_name = 'cartelera/pelicula_form.html'
    success_url = reverse_lazy('pelicula_list')

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['titulo_pagina'] = f'Editar película: {self.object.titulo}'
        return context

class PeliculaDeleteView(DeleteView):
    model = Pelicula
    template_name = 'cartelera/pelicula_confirm_delete.html'
    context_object_name = 'pelicula'
    success_url = reverse_lazy('pelicula_list')
