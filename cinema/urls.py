from django.contrib import admin
from django.urls import path
from rest_framework_simplejwt.views import TokenObtainPairView, TokenRefreshView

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
from cartelera.api_views import (
    PeliculaListCreateAPIView,
    PeliculaRetrieveUpdateDestroyAPIView,
    PeliculasTopVendidasAPIView,
)
from ventas.api_views import (
    EntradaListCreateAPIView,
    SnackCompraListAPIView,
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

    # Reforzamiento 04 - Ejercicio 5: Autenticación JWT
    path('api/token/', TokenObtainPairView.as_view(), name='token_obtain_pair'),
    path('api/token/refresh/', TokenRefreshView.as_view(), name='token_refresh'),

    # Reforzamiento 04 - Ejercicios 2, 3 y 4: APIs REST con DRF
    path('api/peliculas/', PeliculaListCreateAPIView.as_view(), name='api_peliculas'),
    path('api/peliculas/<int:pk>/', PeliculaRetrieveUpdateDestroyAPIView.as_view(), name='api_pelicula_detail'),
    path('api/peliculas/top-vendidas/', PeliculasTopVendidasAPIView.as_view(), name='api_peliculas_top'),
    path('api/entradas/', EntradaListCreateAPIView.as_view(), name='api_entradas'),
    path('api/snacks/', SnackCompraListAPIView.as_view(), name='api_snacks'),
]
