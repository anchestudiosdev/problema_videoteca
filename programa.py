# Angie tatiana echeverri lópez
# 213022B_2201
# Ingeniería de sistemas
# Código fuente: Autoría propia

from contar_titulos import contar_titulos

# Matriz:
# [Título, Año, Calificación (1-10), Género]

videoteca = [
    ["Blanca nieves", 2010, 9, "Fantasía"],
    ["Titanic", 1997, 8, "Drama"],
    ["Avatar", 2009, 7, "Aventura"],
    ["Interstellar", 2014, 10, "Ciencia Ficción"],
    ["Joker", 2019, 8, "Drama"],
    ["Frozen", 2013, 6, "Animación"],
    ["Rapunzel", 2022, 9, "Animación"]
]

# Datos de prueba
calificacion_umbral = 8
anio_limite = 2016

# Llamado al módulo
resultado = contar_titulos(videoteca, calificacion_umbral, anio_limite)

# Mostrar resultado
print("Total de títulos que cumplen los dos criterios:", resultado)