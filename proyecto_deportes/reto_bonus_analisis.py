"""
Reto Bonus — Análisis avanzado de la plantilla
==============================================

Trabajas sobre la misma lista de jugadores que carga la Fase 3 (cada jugador
es un diccionario con: nombre, goles, partidos, minutos, amarillas, faltas).

Esta vez SIN andamiaje: solo tienes la firma, el objetivo y los casos a pasar.
Tú escribes todo el cuerpo (bucles, lógica y casos borde).

Completa las TRES funciones:

1. jugador_mas_indisciplinado(jugadores)
      Devuelve el NOMBRE del jugador con más amarillas.
      Lista vacía -> None.

2. promedio_minutos(jugadores)
      Devuelve el promedio de minutos jugados.
      Lista vacía -> 0.

3. goles_por_partido(jugador)
      Recibe UN jugador (un diccionario) y devuelve sus goles divididos entre
      sus partidos, redondeado a 2 decimales (usa round(x, 2)).
      Si el jugador tiene 0 partidos -> 0 (no dividas entre cero).
"""


def jugador_mas_indisciplinado(jugadores):
    max_tarjetas = -1
    jugador_indisc = None
    for jugador in jugadores:
        if jugador["amarillas"] > max_tarjetas:
            jugador_indisc = jugador["nombre"]
            max_tarjetas = jugador["amarillas"]
    return jugador_indisc


def promedio_minutos(jugadores):
    minutos = 0
    try:
        for jugador in jugadores:
            minutos += jugador["minutos"]
        return minutos / len(jugadores)
    except ZeroDivisionError:
        return 0

def goles_por_partido(jugador):
    goles_jugador = 0
    try:
        goles_jugador += jugador["goles"]
        total_goles = goles_jugador / jugador["partidos"]
        return round(total_goles, 2)
    except ZeroDivisionError:
        return 0
