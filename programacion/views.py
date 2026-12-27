from django.views.generic import ListView
from .models import Funcion

class FuncionesEconomicasView(ListView):
    model = Funcion
    template_name = 'programacion/funciones_list.html'
    context_object_name = 'funciones'

    def get_queryset(self):
        return Funcion.objects.filter(precio__lte=15, estado__icontains='activ').order_by('precio')

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['titulo'] = 'Funciones económicas'
        context['total'] = self.object_list.count()
        return context

class FuncionesPremiumView(ListView):
    model = Funcion
    template_name = 'programacion/funciones_list.html'
    context_object_name = 'funciones'

    def get_queryset(self):
        return Funcion.objects.filter(precio__gt=15, estado__icontains='activ').order_by('-precio')

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['titulo'] = 'Funciones premium'
        context['total'] = self.object_list.count()
        return context

class FuncionesNoDisponiblesView(ListView):
    model = Funcion
    template_name = 'programacion/funciones_list.html'
    context_object_name = 'funciones'

    def get_queryset(self):
        return Funcion.objects.exclude(estado__icontains='activ').order_by('fecha_hora')

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['titulo'] = 'Funciones no disponibles'
        context['total'] = self.object_list.count()
        return context
