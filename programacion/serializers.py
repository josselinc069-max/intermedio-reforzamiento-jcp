from rest_framework import serializers
from .models import Funcion

class FuncionSerializer(serializers.ModelSerializer):
    pelicula_titulo = serializers.CharField(source='pelicula.titulo', read_only=True)
    sala_nombre = serializers.CharField(source='sala.nombre', read_only=True)

    class Meta:
        model = Funcion
        fields = ['id', 'pelicula', 'pelicula_titulo', 'sala', 'sala_nombre', 'fecha_hora', 'precio', 'estado']
