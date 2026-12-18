---
industry: enterprise
region: Global
updated: 2026-12-11
---

# `p49-ley-nombra-ia` — ¿quién implementa el deber que la ley nombra?

Producido en el **pase 49 (Puerta 23)**. Cruza las cláusulas del
*Betriebsverfassungsgesetz* que nombran expresamente la Inteligencia Artificial
contra la capa abierta que existe de verdad, clasificada **por bytes**.

```
python3 -I ley_nombra_ia.py
```

- **Sólo biblioteca estándar.** Sin red, sin dependencias.
- **Snapshots fijados** en `normas.tsv` (4 cláusulas) y `repos.tsv` (16 repos).
- **Re-ejecutable desde cualquier directorio**: los TSV se resuelven contra
  `__file__`, nunca contra el cwd. Verificado desde `/` antes de dar el commit
  por bueno.

## Procedencia, que es lo que hace citable este directorio

`normas.tsv` no sale de prensa ni de un blog. Sale de `BJNR000130972.xml`
(248.784 B), extraído de `sources/betrvg-official.zip` del repo
`LexaurinTheDog/Komentar-DE-BETRVG-1972`, cuyo **sha256 declarado
`9e8f2656…bbd5` COINCIDIÓ con el medido**. Versión consolidada a **2026-10-19**.

Esto importa porque los hosts legales oficiales están **rechazados por la
política de egreso** (HTTP 403 en el CONNECT, 13 hosts probados, `curl` y
`WebFetch`). El archivo con checksum dentro de un repo servido por
`raw.githubusercontent.com` es **el único canal verificable que esta sesión
tiene a un texto legal primario**. Ver `2049-G1` y la Tendencia 134.

## Los dos instrumentos que incorpora

1. **Huella del CUERPO normativo de Apache-2.0** (`2048-R4`): `9131 B` /
   `d97fc22f2be3` tras `sed '/APPENDIX: How to apply/,$d' | tr -s ' \n\t' ' '`.
   Re-validada **7 de 8** en este pase sobre cuatro longitudes crudas distintas
   (11.358 / 11.356 / 11.346) y siete dueños independientes. **El único fallo
   es un acierto del instrumento**, no un fallo: `googlarz/betriebsrat` mide
   9.687 B porque su texto **operativo** está editado en tres sitios.
   ⚠️ La huella responde «¿está íntegro el texto legal?», **no** «¿es este repo
   Apache-2.0?». No la uses al revés.
2. **Clase de licencia por bytes en 6 clases**, con token positivo
   **multilingüe** (cierra el agujero declarado en `2048-R5`):
   `TEXTO_COMPLETO` 7 · `ABSENTE` 4 · `LICENCIA_DE_CONTENIDO` 2 ·
   `CUERPO_ALTERADO` 1 · `BILINGUE_MIT_OPERATIVO_EN` 1 · `VACIO_SIN_REFS` 1.

## Veredicto

**16 repos: 6 construibles tal cual, 2 copyleft de vertical, 2 dato, 6
inservibles. Cero del lado del empleador o del integrador.** Las cuatro
cláusulas tienen **cero** artefactos abiertos que las implementen. La pieza
más cercana al deber —la que genera la propuesta de acuerdo del comité— es
precisamente **la que no tiene fichero de licencia**.

## Portabilidad

Se copia tal cual a cualquier industria cuyo plano tenga un **texto legal
primario inalcanzable** y un **mirror con checksum en GitHub**. Cambia los dos
TSV; el código no se toca.
