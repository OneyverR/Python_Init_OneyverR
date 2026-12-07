"""
Proyecto Analizador Deportivo — FASE 2: Refactor en funciones
=============================================================

En la Fase 1 calculaste todo en un script lineal. Ahora que dominas def,
organizamos esa lógica en FUNCIONES reutilizables: cada cálculo en su propia
función que recibe datos y devuelve un resultado.

La ventaja profesional: con estas funciones podrás analizar CUALQUIER plantilla
o marcador sin reescribir nada (y son fáciles de probar con pytest).

Completa las TRES funciones:

1. calcular_goles_equipo(plantilla)
      Suma los goles de todos los jugadores. Lista vacía -> 0.

2. maximo_goleador(plantilla)
      Nombre del jugador con más goles. Lista vacía -> None.
      (Cuida el valor inicial del máximo, como aprendiste en el reto integrador.)

3. resultado_partido(goles_local, goles_visitante)
      Devuelve "Victoria local", "Empate" o "Victoria visitante".

Con los datos de abajo, el programa debe mostrar 3-1, goleador "Dorlan Pabón"
y "Victoria local".
"""

# --- Datos del partido (no los modifiques) ---
local = "Atlético Nacional"
visitante = "Millonarios"
goles_visitante = 1

plantilla = [
    {"nombre": "Dorlan Pabón", "goles": 2, "asistencias": 1, "minutos": 90},
    {"nombre": "Jefferson Duque", "goles": 1, "asistencias": 0, "minutos": 78},
    {"nombre": "Daniel Ruiz", "goles": 0, "asistencias": 2, "minutos": 90},
]


def calcular_goles_equipo(plantilla):
    # TODO: recorre la plantilla y devuelve la suma de los goles.
    # (Mismo patrón que total_goles del reto integrador.)
    total_goles = 0
    for jugador in plantilla:
        total_goles += jugador["goles"]
    return total_goles   # ← reemplaza esto por tu solución


def maximo_goleador(plantilla):
    # TODO: devuelve el nombre del jugador con más goles (None si la plantilla
    # está vacía). Recuerda el valor inicial del máximo para que funcione
    # incluso si todos tienen 0 goles.
    max_goles = -1
    goleador = None
    for jugador in plantilla:
        if jugador["goles"] > max_goles:
            goleador = jugador["nombre"]
            max_goles = jugador["goles"]
    return goleador


def resultado_partido(goles_local, goles_visitante):
    # TODO: compara los dos marcadores con if/elif/else y devuelve
    # "Victoria local", "Empate" o "Victoria visitante".
    resultado_final = None
    if goles_local > goles_visitante: 
       resultado_final = "Victoria local"
    elif goles_visitante > goles_local:
       resultado_final = "Victoria visitante"
    else:
        resultado_final = "Empate"
    return resultado_final


# --- Programa principal: usa las funciones (funciona cuando las completes) --------------------------------------------------------

if __name__ == "__main__":
    goles_local = calcular_goles_equipo(plantilla)

    print("=" * 44)
    print(f"  {local}  {goles_local} - {goles_visitante}  {visitante}")
    print("=" * 44)

    for jugador in plantilla:
        print(f"- {jugador['nombre']}: {jugador['goles']} goles")

    print(f"\nMáximo goleador: {maximo_goleador(plantilla)}")
    print(f"Resultado: {resultado_partido(goles_local, goles_visitante)}")
