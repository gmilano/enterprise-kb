# p60 — El cese del custodio (Puerta 34)

Puerta 34: **¿qué pasa cuando el custodio se va?** Hereda el plano del pase 59, que dejó el rol
establecido como propiedad del par *(organización, proyecto)* y sin padrón.

## Qué hay aquí

- **`auditoria.py`** — la puerta pre-commit de este pase. **70 controles**, escrita y corrida
  ANTES del commit. Afirma en código las convenciones de ESTA KB, que son **opuestas a las de
  `energy`** en varios ficheros: tres ficheros PREPONEN un blockquote descendente, dos PREPONEN
  sección fechada descendente, `intel/market.md` prepone dentro de cada región, y
  `intel/trends.md` y `compose/patterns.md` **APENDAN en orden ASCENDENTE**. Nada de eso se
  heredó: se midió sobre el árbol pre-pase.
- **`repos.tsv`** — los 28 repositorios publicados por este pase con licencia, estrellas y último
  push tal como los devolvió `search/repositories` el 2026-12-22, más el nombre canónico donde el
  publicado no lo era.

## Las tres cosas que esta puerta corrigió de su propio pase

1. **`C24` disparó sobre prosa nueva**, y la causa es la que `energy` 64 ya había aislado: un
   control **de línea** sobre prosa plegada a 90 columnas, con el calificador cayendo en la línea
   siguiente. **Se movió el calificador; el control NO se relajó.** Reproducción exacta del mismo
   defecto en otra KB y sobre otro control.
2. **Se borró un control vacuo** (`ck(True, ...)`): un control que no puede fallar no es un control,
   y contarlo infla el marcador. **68 → 67 antes de añadir la red.**
3. **El umbral simbólico se volvió numérico**: la cláusula de contrato decía *«tras N meses»* y
   ahora dice **6 meses**, que es el único umbral medido en todo el plano
   (`ossf/security-insights-spec`, `docs/GOVERNANCE.md:88`, estado `Emeritus`).

## Lo que NO se hizo, declarado

🔴 **`0 de 8` artefactos EJECUTADOS** (`2060-G2`, quinto pase con esta deuda). Todo se leyó por
bytes con `git ls-tree` + `git show`; **`ossf/si-tooling` no se clonó ni se corrió**. Ningún
repositorio de tercero se ejecutó en este pase: **35.º pase consecutivo**.

## Cómo correrla

```sh
python3 -I auditoria.py            # completa, con barrido de liveness (≈7 s)
SKIP_NET=1 python3 -I auditoria.py # sólo estructura, sin red
```

El barrido de liveness usa **`git ls-remote` y cuenta `refs`**, no `curl -sI`: `github.com`
devuelve **403 para nombres reales Y para el control inventado** a través de este proxy, 5.º pase
consecutivo, así que es ciego. Y `rc` después de una tubería informa de la tubería, no de git
(`60-L2` de `energy` 64) — por eso se cuentan refs y no se lee el código de salida.
