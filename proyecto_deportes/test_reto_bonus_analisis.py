import pytest

from reto_bonus_analisis import (
    jugador_mas_indisciplinado,
    promedio_minutos,
    goles_por_partido,
)


PLANTILLA = [
    {"nombre": "Morelos", "goles": 8, "partidos": 14, "minutos": 1100, "amarillas": 3, "faltas": 19},
    {"nombre": "Sarmiento", "goles": 7, "partidos": 17, "minutos": 1400, "amarillas": 4, "faltas": 16},
    {"nombre": "Cardona", "goles": 6, "partidos": 16, "minutos": 1250, "amarillas": 9, "faltas": 28},
    {"nombre": "Moreno", "goles": 4, "partidos": 15, "minutos": 950, "amarillas": 2, "faltas": 12},
]


# --- jugador_mas_indisciplinado ---
def test_mas_indisciplinado():
    assert jugador_mas_indisciplinado(PLANTILLA) == "Cardona"


def test_mas_indisciplinado_vacio():
    assert jugador_mas_indisciplinado([]) is None


def test_mas_indisciplinado_todos_en_cero():
    # Caso borde: si nadie tiene amarillas, debe devolver un jugador, no None
    equipo = [{"nombre": "A", "amarillas": 0}, {"nombre": "B", "amarillas": 0}]
    assert jugador_mas_indisciplinado(equipo) == "A"


# --- promedio_minutos ---
def test_promedio_minutos():
    # (1100 + 1400 + 1250 + 950) / 4 = 1175.0
    assert promedio_minutos(PLANTILLA) == 1175.0


def test_promedio_minutos_vacio():
    assert promedio_minutos([]) == 0


# --- goles_por_partido ---
@pytest.mark.parametrize("jugador, esperado", [
    ({"goles": 8, "partidos": 14}, 0.57),
    ({"goles": 7, "partidos": 17}, 0.41),
    ({"goles": 10, "partidos": 5}, 2.0),
])
def test_goles_por_partido(jugador, esperado):
    assert goles_por_partido(jugador) == esperado


def test_goles_por_partido_sin_partidos():
    # Caso borde: 0 partidos -> 0 (no dividir entre cero)
    assert goles_por_partido({"goles": 3, "partidos": 0}) == 0
