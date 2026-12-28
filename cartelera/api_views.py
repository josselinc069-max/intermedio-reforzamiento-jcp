from django.db.models import Count, Q
from rest_framework import generics, status
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response
from .models import Pelicula
from .serializers import PeliculaSerializer

# 2a y 3: Listado (con filtro ?search=) y Creación de películas
class PeliculaListCreateAPIView(generics.ListCreateAPIView):
    serializer_class = PeliculaSerializer
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        queryset = Pelicula.objects.all().order_by('id')
        search = self.request.query_params.get('search', '').strip()
        if search:
            queryset = queryset.filter(titulo__icontains=search)
        return queryset

# 2b: Detalle, Actualización y Eliminación de película
class PeliculaRetrieveUpdateDestroyAPIView(generics.RetrieveUpdateDestroyAPIView):
    queryset = Pelicula.objects.all()
    serializer_class = PeliculaSerializer
    permission_classes = [IsAuthenticated]

# 4: Endpoint personalizado: Películas más vendidas (solo vendido=True)
class PeliculasTopVendidasAPIView(generics.ListAPIView):
    permission_classes = [IsAuthenticated]

    def get(self, request, *args, **kwargs):
        peliculas = (
            Pelicula.objects.annotate(
                total_entradas_vendidas=Count(
                    'funcion__entrada',
                    filter=Q(funcion__entrada__vendido=True)
                )
            )
            .filter(total_entradas_vendidas__gt=0)
            .order_by('-total_entradas_vendidas')
        )
        data = [
            {
                'titulo': p.titulo,
                'genero': p.genero,
                'total_entradas_vendidas': p.total_entradas_vendidas,
            }
            for p in peliculas
        ]
        return Response(data, status=status.HTTP_200_OK)
