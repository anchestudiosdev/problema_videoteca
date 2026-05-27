# Angie tatiana echeverri lópez
# 213022B_2201
# Ingeniería de sistemas
# Código fuente: Autoría propia

# Módulo para contar títulos que cumplen las condiciones - lógica de negocio

def contar_titulos(matriz, calificacion_umbral, anio_limite):

    contador = 0

    for fila in matriz:

        anio = fila[1]
        calificacion = fila[2]

        # Verificar condiciones
        if calificacion >= calificacion_umbral and anio >= anio_limite:
            contador += 1

    return contador
