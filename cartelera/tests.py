from django.shortcuts import render

def lista_cartelera(request):
    peliculas = [
        {'titulo': 'Duna: Parte Dos', 'genero': 'Ciencia Ficción', 'duracion': 166, 'clasificacion': 'PG-13'},
        {'titulo': 'Intensa-Mente 2', 'genero': 'Animación', 'duracion': 96, 'clasificacion': 'APT'},
        {'titulo': 'Oppenheimer', 'genero': 'Drama', 'duracion': 180, 'clasificacion': '+14'},
        {'titulo': 'Super Mario Bros', 'genero': 'Aventura', 'duracion': 92, 'clasificacion': 'APT'},
        {'titulo': 'Batman', 'genero': 'Acción', 'duracion': 176, 'clasificacion': '+14'},
        {'titulo': 'Toy Story', 'genero': 'Animación', 'duracion': 81, 'clasificacion': 'APT'},
    ]
    return render(request, 'cartelera/cartelera.html', {'peliculas': peliculas})