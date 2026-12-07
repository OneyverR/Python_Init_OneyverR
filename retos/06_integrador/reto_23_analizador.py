"""
Reto Integrador — Analizador de jugadores
==========================================

¡El reto final de fundamentos! Combina todo lo que aprendiste:
funciones, listas de diccionarios, bucles for, condicionales if, y
manejo de casos borde (la lista vacía).

Los datos son una lista de jugadores; cada jugador es un diccionario con
las claves "nombre" y "goles". Por ejemplo:

    jugadores = [
        {"nombre": "Pabón", "goles": 2},
        {"nombre": "Duque", "goles": 1},
        {"nombre": "Ruiz",  "goles": 0},
    ]

Completa las TRES funciones de abajo:

1. total_goles(jugadores)
      Devuelve la suma de los goles de todos los jugadores.
      Lista vacía -> 0.

2. goleador(jugadores)
      Devuelve el NOMBRE del jugador con más goles.
      Lista vacía -> None.

3. promedio_goles(jugadores)
      Devuelve el promedio de goles por jugador.
      Lista vacía -> 0.

Con el ejemplo de arriba:
    total_goles(jugadores)     -> 3
    goleador(jugadores)        -> "Pabón"
    promedio_goles(jugadores)  -> 1.0
"""


def total_goles(jugadores):
    # TODO: recorre la lista y acumula los goles de cada jugador.
    # Pista (reto 13 y 19): empieza en 0 y suma jugador["goles"] en cada vuelta.
    t_goles = 0
    for jugador in jugadores:
        t_goles += jugador["goles"]
    return t_goles   # ← reemplaza esto por tu solución


def goleador(jugadores):
    # TODO: devuelve el nombre del jugador con más goles.
    # Pista (Fase 1 del proyecto): lleva el "máximo hasta ahora" y su nombre.
    # Piensa qué devolver si la lista está vacía (no hay goleador).
    goleador = None
    max_goles = -1
    for jugador in jugadores:
        if jugador["goles"] > max_goles: 
            goleador = jugador["nombre"]
            max_goles = jugador["goles"]
    return goleador   # ← reemplaza esto por tu solución


def promedio_goles(jugadores):
    # TODO: devuelve el promedio de goles por jugador (total entre cantidad).
    # Pista (reto 19): cuidado con la lista vacía para no dividir entre cero.
    try:
        goles = 0
        for jugador in jugadores:
            goles += jugador["goles"]
        return goles /len(jugadores)
    except ZeroDivisionError:
        return 0
