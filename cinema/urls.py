"""
URL configuration for cinema project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/6.1/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import path
from cartelera.views import lista_cartelera, peliculas_por_duracion, cine_estadisticas
from programacion.views import funciones_economicas, funciones_premium, funciones_no_disponibles

urlpatterns = [
    path('admin/', admin.site.urls),
    path('cartelera/', lista_cartelera, name='cartelera'),

    # Reforzamiento 02 - Ejercicios 1 y 2
    path('peliculas/por-duracion/', peliculas_por_duracion, name='peliculas_por_duracion'),
    path('cine/estadisticas/', cine_estadisticas, name='cine_estadisticas'),

    # Reforzamiento 02 - Ejercicio 3
    path('funciones/economicas/', funciones_economicas, name='funciones_economicas'),
    path('funciones/premium/', funciones_premium, name='funciones_premium'),
    path('funciones/no-disponibles/', funciones_no_disponibles, name='funciones_no_disponibles'),
]
