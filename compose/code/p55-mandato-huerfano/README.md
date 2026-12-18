---
industry: enterprise
region: Global
updated: 2026-12-15
---

# `p55-mandato-huerfano` — la herramienta del pase 55 (Puerta 29)

Tres instrumentos que este pase necesitó y que las nominaciones de los pases 53 y 54 exigen que
queden en código, no en prosa:

1. **`control_negativo_par()`** — un control negativo de normalizador con **tres** estados, no dos.
   La nominación nº 5 del pase 54 pedía «una cadena canónica que el normalizador no debe alterar»,
   medida sobre la salida. **Medida sólo sobre la salida no distingue «lo rompí yo» de «la fuente
   nunca lo tuvo».** El veredicto es el par `(crudo, normalizado)`:
   `OK` · `FUENTE` · `NORMALIZADOR`.
2. **`clase_de_procedencia()`** — clasifica un espejo por lo que **declara**, no por con quién
   coincide (`T357`), y distingue **acto original** (`CELEX:3…`) de **texto consolidado**
   (`CELEX:0…`), que es lo que permitió medir vigencia en este pase.
3. **`recuento()`** — devuelve `(subcadena, palabra, es_cota)`. Los positivos salen marcados como
   **cota superior** porque el canal de censo no ancla fronteras de palabra (`T361`); los ceros
   salen como exactos.

**Ejecución:** `python3 -I mandato_huerfano.py` — sin dependencias, sin red, sin leer el repo.
Las aserciones son los datos medidos en el pase 55.
