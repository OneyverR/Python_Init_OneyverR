import pytest

from reto_23_analizador import total_goles, goleador, promedio_goles


# Datos de ejemplo reutilizables
EQUIPO = [
    {"nombre": "Pabón", "goles": 2},
    {"nombre": "Duque", "goles": 1},
    {"nombre": "Ruiz", "goles": 0},
]


# --- total_goles ---
@pytest.mark.parametrize("jugadores, esperado", [
    (EQUIPO, 3),
    ([{"nombre": "Solo", "goles": 5}], 5),
    ([{"nombre": "A", "goles": 0}, {"nombre": "B", "goles": 0}], 0),
])
def test_total_goles(jugadores, esperado):
    assert total_goles(jugadores) == esperado


def test_total_goles_lista_vacia():
    # Caso borde: sin jugadores, el total es 0
    assert total_goles([]) == 0


# --- goleador ---
@pytest.mark.parametrize("jugadores, esperado", [
    (EQUIPO, "Pabón"),
    ([{"nombre": "Solo", "goles": 5}], "Solo"),
    ([{"nombre": "A", "goles": 1}, {"nombre": "B", "goles": 9}], "B"),
])
def test_goleador(jugadores, esperado):
    assert goleador(jugadores) == esperado


def test_goleador_lista_vacia():
    # Caso borde: sin jugadores, no hay goleador
    assert goleador([]) is None


# --- promedio_goles ---
@pytest.mark.parametrize("jugadores, esperado", [
    (EQUIPO, 1.0),
    ([{"nombre": "Solo", "goles": 5}], 5.0),
    ([{"nombre": "A", "goles": 2}, {"nombre": "B", "goles": 4}], 3.0),
])
def test_promedio_goles(jugadores, esperado):
    assert promedio_goles(jugadores) == esperado


def test_promedio_goles_lista_vacia():
    # Caso borde: sin jugadores, el promedio es 0 (no dividir entre cero)
    assert promedio_goles([]) == 0
