import pytest

from fase_2_funciones import (
    calcular_goles_equipo,
    maximo_goleador,
    resultado_partido,
)


EQUIPO = [
    {"nombre": "Dorlan Pabón", "goles": 2},
    {"nombre": "Jefferson Duque", "goles": 1},
    {"nombre": "Daniel Ruiz", "goles": 0},
]


# --- calcular_goles_equipo ---
@pytest.mark.parametrize("plantilla, esperado", [
    (EQUIPO, 3),
    ([{"nombre": "Solo", "goles": 4}], 4),
    ([{"nombre": "A", "goles": 0}, {"nombre": "B", "goles": 0}], 0),
])
def test_calcular_goles_equipo(plantilla, esperado):
    assert calcular_goles_equipo(plantilla) == esperado


def test_goles_equipo_vacio():
    assert calcular_goles_equipo([]) == 0


# --- maximo_goleador ---
def test_maximo_goleador_normal():
    assert maximo_goleador(EQUIPO) == "Dorlan Pabón"


def test_maximo_goleador_todos_en_cero():
    # Caso borde: si todos tienen 0 goles, debe devolver un jugador, no None
    equipo = [{"nombre": "A", "goles": 0}, {"nombre": "B", "goles": 0}]
    assert maximo_goleador(equipo) == "A"


def test_maximo_goleador_vacio():
    assert maximo_goleador([]) is None


# --- resultado_partido ---
@pytest.mark.parametrize("gl, gv, esperado", [
    (3, 1, "Victoria local"),
    (1, 3, "Victoria visitante"),
    (2, 2, "Empate"),
    (0, 0, "Empate"),          # caso borde: 0-0 también es empate
])
def test_resultado_partido(gl, gv, esperado):
    assert resultado_partido(gl, gv) == esperado
