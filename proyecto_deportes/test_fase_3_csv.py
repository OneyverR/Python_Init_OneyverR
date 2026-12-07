from fase_3_csv import cargar_jugadores


def test_carga_dos_jugadores(tmp_path):
    csv = tmp_path / "jugadores.csv"
    csv.write_text(
        "nombre,goles,partidos,minutos,amarillas,faltas\n"
        "Ana,3,10,800,2,15\n"
        "Luis,5,12,900,1,20\n",
        encoding="utf-8",
    )
    jugadores = cargar_jugadores(str(csv))
    assert jugadores == [
        {"nombre": "Ana", "goles": 3, "partidos": 10,
         "minutos": 800, "amarillas": 2, "faltas": 15},
        {"nombre": "Luis", "goles": 5, "partidos": 12,
         "minutos": 900, "amarillas": 1, "faltas": 20},
    ]


def test_los_numeros_son_enteros(tmp_path):
    # Caso borde: los campos numéricos deben quedar como int, no como texto
    csv = tmp_path / "jugadores.csv"
    csv.write_text(
        "nombre,goles,partidos,minutos,amarillas,faltas\n"
        "Ana,3,10,800,2,15\n",
        encoding="utf-8",
    )
    jugador = cargar_jugadores(str(csv))[0]
    assert isinstance(jugador["goles"], int)
    assert isinstance(jugador["faltas"], int)


def test_solo_encabezado_da_lista_vacia(tmp_path):
    # Caso borde: un CSV con solo el encabezado no tiene jugadores
    csv = tmp_path / "jugadores.csv"
    csv.write_text("nombre,goles,partidos,minutos,amarillas,faltas\n", encoding="utf-8")
    assert cargar_jugadores(str(csv)) == []


def test_archivo_inexistente_da_lista_vacia(tmp_path):
    # Caso borde: si el archivo no existe, devuelve [] (no se rompe)
    assert cargar_jugadores(str(tmp_path / "no_existe.csv")) == []
