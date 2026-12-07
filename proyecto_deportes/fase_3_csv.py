"""
Proyecto Analizador Deportivo — FASE 3: Leer datos desde un CSV real
====================================================================

Hasta ahora los jugadores estaban escritos en el código. En la Fase 3 los
sacamos a un archivo 'jugadores.csv' y los LEEMOS desde ahí, convirtiendo
el texto del archivo en estructuras de datos (lista de diccionarios).

Combina lo que ya sabes: archivos (with open), try/except, strings (.strip,
.split), conversión con int(), listas y diccionarios. ¡Sin librerías nuevas!

-------------------------------------------------------------------------
SOBRE LOS DATOS (importante):
  - Los GOLES son REALES: goleadores de Atlético Nacional, temporada 2026-II,
    según prensa deportiva (Morelos 8, Sarmiento 7, Cardona 6, Moreno 4).
  - Las columnas partidos, minutos, amarillas y faltas son VALORES DE
    PRÁCTICA (ilustrativos), NO cifras oficiales. Las fuentes no publican
    esos datos por jugador de forma consistente, así que son para el ejercicio.
-------------------------------------------------------------------------

Tu tarea: completa la función cargar_jugadores(ruta). Debe:
  1. Abrir el CSV y leer sus líneas.
  2. Saltar el encabezado (la primera línea) y, por cada línea de datos,
     crear un diccionario con los campos (convirtiendo los números con int()).
  3. Devolver la lista de jugadores. Si el archivo no existe, devolver [].

El programa principal (abajo) ya usa tus funciones de la Fase 2 para analizar.
"""

# Reutilizamos las funciones de la Fase 2 (esto es importar un módulo propio)
from fase_2_funciones import calcular_goles_equipo, maximo_goleador
from reto_bonus_analisis import (
    jugador_mas_indisciplinado,
    promedio_minutos,
    goles_por_partido,
)


def cargar_jugadores(ruta):
    jugadores = []
    try:
        with open(ruta, "r", encoding="utf-8") as f:
            lineas = f.readlines()

        for linea in lineas[1:]:                 # lineas[1:] salta el encabezado
            partes = linea.strip().split(",")    # p. ej. ["Alfredo Morelos", "8", "14", ...]

            # Cada columna del CSV -> una clave del diccionario (números con int)
            jugador = {
                "nombre": partes[0],
                "goles": int(partes[1]),
                "partidos": int(partes[2]),
                "minutos": int(partes[3]),
                "amarillas": int(partes[4]),
                "faltas": int(partes[5])
            }
            jugadores.append(jugador)

        return jugadores
    except FileNotFoundError:
        return []


# --- Programa principal: analiza el CSV (funciona cuando completes la función) ---
if __name__ == "__main__":
    # Ejecuta este archivo desde la raíz del proyecto:
    #   python proyecto_deportes/fase_3_csv.py
    jugadores = cargar_jugadores("proyecto_deportes/jugadores.csv")

    if not jugadores:
        print("No se pudieron cargar los jugadores (¿existe el CSV?).")
    else:
        print("=" * 50)
        print("  ANÁLISIS — Goleadores de Atlético Nacional 2026-II")
        print("=" * 50)
        print(f"Jugadores cargados: {len(jugadores)}")
        print(f"Goles del equipo:   {calcular_goles_equipo(jugadores)}")
        print(f"Máximo goleador:    {maximo_goleador(jugadores)}")

        total_amarillas = 0
        total_faltas = 0
        for jugador in jugadores:
            total_amarillas += jugador["amarillas"]
            total_faltas += jugador["faltas"]
        print(f"Total amarillas:    {total_amarillas}")
        print(f"Total faltas:       {total_faltas}")

        # --- Análisis avanzado (funciones del reto bonus) ---
        print(f"Más indisciplinado: {jugador_mas_indisciplinado(jugadores)}")
        print(f"Promedio minutos:   {promedio_minutos(jugadores)}")
        print("\nGoles por partido (singular -> un jugador por vuelta):")
        for jugador in jugadores:
            print(f"  {jugador['nombre']}: {goles_por_partido(jugador)}")

        print("\n(Goles reales; minutos/partidos/amarillas/faltas son de práctica)")
