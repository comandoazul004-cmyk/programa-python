# ======================================================
# UNIVERSIDAD NACIONAL ABIERTA Y A DISTANCIA - UNAD
# FASE 5 - FUNDAMENTOS DE PROGRAMACIÓN
#
# Estudiante: John Alexander Muñoz
# Grupo: 912
#
# Problema: Videoteca Digital
# ======================================================


# MATRIZ DE DATOS
videoteca = [
    ["Avatar", 2009, 8.5, "Ciencia Ficcion"],
    ["Avengers Endgame", 2019, 9.0, "Accion"],
    ["Titanic", 1997, 8.0, "Drama"],
    ["Joker", 2019, 8.7, "Drama"],
    ["Interstellar", 2014, 9.1, "Ciencia Ficcion"],
    ["Encanto", 2021, 7.8, "Animacion"],
    ["Top Gun Maverick", 2022, 8.6, "Accion"]
]


# FUNCION PARA CONTAR TITULOS
def contar_titulos(matriz, umbral, año_limite):

    contador = 0

    for titulo in matriz:

        calificacion = titulo[2]
        año = titulo[1]

        if calificacion >= umbral and año >= año_limite:
            contador += 1

    return contador


# DATOS DE PRUEBA
umbral = 8
año_limite = 2015


# LLAMADO DE LA FUNCION
resultado = contar_titulos(videoteca, umbral, año_limite)


# SALIDA
print("Cantidad de títulos que cumplen los criterios:", resultado)
