from rest_framework import generics
from rest_framework.permissions import IsAuthenticated
from .models import Entrada, SnackCompra
from .serializers import EntradaSerializer, SnackCompraSerializer

# 2c: Listado y registro de entradas con detalle anidado de función
class EntradaListCreateAPIView(generics.ListCreateAPIView):
    queryset = Entrada.objects.select_related('funcion', 'funcion__pelicula', 'funcion__sala').all().order_by('id')
    serializer_class = EntradaSerializer
    permission_classes = [IsAuthenticated]

# 3: Listado y búsqueda (?search=) de compras de snacks
class SnackCompraListAPIView(generics.ListAPIView):
    serializer_class = SnackCompraSerializer
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        queryset = SnackCompra.objects.all().order_by('id')
        search = self.request.query_params.get('search', '').strip()
        if search:
            queryset = queryset.filter(producto__icontains=search)
        return queryset
