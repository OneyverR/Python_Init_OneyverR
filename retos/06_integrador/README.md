# Reto Integrador — Cierre de Fundamentos 🏆

Un único reto que **combina todo lo aprendido** en el curso de fundamentos:
funciones, listas de diccionarios, bucles, condicionales y manejo de casos borde.

| Reto | Archivo | Combina |
|------|---------|---------|
| 23 | `reto_23_analizador.py` | funciones + listas de dicts + `for`/`if` + caso borde |

## Qué construyes

Tres funciones que analizan una lista de jugadores (cada uno un diccionario):

- `total_goles(jugadores)` → suma de goles.
- `goleador(jugadores)` → nombre del máximo goleador.
- `promedio_goles(jugadores)` → promedio de goles por jugador.

Cada una debe manejar el **caso borde de la lista vacía**. Es, además, un ensayo
directo de la Fase 2 del proyecto deportivo (misma lógica, pero en funciones).

## Cómo resolverlo

1. Abre `reto_23_analizador.py` y lee el enunciado (docstring).
2. Completa el cuerpo de las tres funciones (reemplaza el `return None`).
3. Corre los tests:

```bash
pytest retos/06_integrador -v
```

Los tests te prueban con varios equipos y con la lista vacía. Cuando los 12
estén en verde, **cierras fundamentos con broche de oro**. 🎉
