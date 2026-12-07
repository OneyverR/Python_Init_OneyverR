# 🏟️ Proyecto: Analizador Deportivo

Un **único proyecto que crece contigo**. Arranca modelando datos de fútbol con
estructuras básicas y, fase a fase, incorpora cada tema nuevo de la ruta hasta
llegar a análisis de datos y Machine Learning.

La idea pedagógica: el código "feo y manual" de la Fase 0 lo vas **refactorizando**
en las siguientes fases. Ese refactor *es* el aprendizaje.

## Fases

| Fase | Refuerza | Qué construyes | Estado |
|------|----------|----------------|--------|
| **0** | variables, tipos, listas, diccionarios, f-strings | Modelas jugadores y un partido; imprimes un resumen | 🟢 Hecha |
| **1** | control de flujo (`if`, `for`) | Calcula goles del equipo, máximo goleador y resultado | ✅ Hecha |
| **2** | funciones | Refactoriza la lógica en funciones reutilizables | ✅ Hecha |
| **3** | ficheros + errores | Lee los jugadores desde un CSV y analiza | 🟡 En curso |
| 4 | NumPy / pandas | Estadísticas: medias, tablas, agrupaciones | ⚪ |
| 5 | matplotlib | Gráficos de rendimiento | ⚪ |
| 6 | scikit-learn | Modelo que predice el resultado de un partido | ⚪ |

## Ejecutar la fase actual

```bash
python proyecto_deportes/fase_3_csv.py
```

Y para verificar tu solución:

```bash
pytest proyecto_deportes -v
```

La Fase 3 es **guiada**: abre `fase_3_csv.py` y completa `cargar_jugadores`, que lee
`jugadores.csv` y lo convierte en una lista de diccionarios (reutiliza tus funciones
de la Fase 2 para el análisis).

### Sobre los datos de `jugadores.csv`
- Los **goles son reales**: goleadores de Atlético Nacional, temporada 2026-II,
  según prensa deportiva (Morelos 8, Sarmiento 7, Cardona 6, Moreno 4).
- Las columnas **partidos, minutos, amarillas y faltas** son **valores de práctica**
  (ilustrativos), **no** cifras oficiales — las fuentes no las publican de forma
  consistente por jugador.
