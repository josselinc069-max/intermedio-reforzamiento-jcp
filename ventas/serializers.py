from rest_framework import serializers
from .models import Entrada, SnackCompra
from programacion.serializers import FuncionSerializer

class EntradaSerializer(serializers.ModelSerializer):
    funcion_detalle = FuncionSerializer(source='funcion', read_only=True)

    class Meta:
        model = Entrada
        fields = ['id', 'funcion', 'asiento', 'vendido', 'funcion_detalle']

class SnackCompraSerializer(serializers.ModelSerializer):
    class Meta:
        model = SnackCompra
        fields = ['id', 'entrada', 'producto', 'cantidad', 'precio_unitario']
