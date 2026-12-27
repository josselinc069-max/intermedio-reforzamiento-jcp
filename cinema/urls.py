from django.contrib import admin
from django.urls import path
from cartelera.views import (
    lista_cartelera,
    peliculas_por_duracion,
    cine_estadisticas,
    PeliculaListView,
    PeliculaDetailView,
    PeliculaCreateView,
    PeliculaUpdateView,
    PeliculaDeleteView,
)
from programacion.views import (
    FuncionesEconomicasView,
    FuncionesPremiumView,
    FuncionesNoDisponiblesView,
)

urlpatterns = [
    path('admin/', admin.site.urls),
    path('cartelera/', lista_cartelera, name='cartelera'),

    # Reforzamiento 02
    path('peliculas/por-duracion/', peliculas_por_duracion, name='peliculas_por_duracion'),
    path('cine/estadisticas/', cine_estadisticas, name='cine_estadisticas'),

    # Reforzamiento 03 - Ejercicios 1 y 2: Listado, búsqueda y CRUD de películas (CBV)
    path('peliculas/', PeliculaListView.as_view(), name='pelicula_list'),
    path('peliculas/<int:pk>/', PeliculaDetailView.as_view(), name='pelicula_detail'),
    path('peliculas/crear/', PeliculaCreateView.as_view(), name='pelicula_create'),
    path('peliculas/<int:pk>/editar/', PeliculaUpdateView.as_view(), name='pelicula_update'),
    path('peliculas/<int:pk>/eliminar/', PeliculaDeleteView.as_view(), name='pelicula_delete'),

    # Reforzamiento 03 - Ejercicio 3: Clasificación de funciones con CBV
    path('funciones/economicas/', FuncionesEconomicasView.as_view(), name='funciones_economicas'),
    path('funciones/premium/', FuncionesPremiumView.as_view(), name='funciones_premium'),
    path('funciones/no-disponibles/', FuncionesNoDisponiblesView.as_view(), name='funciones_no_disponibles'),
]
