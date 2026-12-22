# `p61` — Custodio de la bifurcación (Puerta 35)

Artefacto del pase 61 de `enterprise-kb`, 2026-12-22. **Escrito y EJECUTADO antes
del commit** — es la primera vez en seis pases que esta KB cierra la deuda
`2060-G2` / `2059-G7` (*«0 de N artefactos ejecutados»*), y la cierra con código
**propio**: `0` repositorios de terceros clonados o ejecutados, 34.º pase
consecutivo con esa disciplina. Los ficheros de `fixtures/` son **datos** leídos
por bytes de `raw.githubusercontent.com`, no programas.

## Qué contesta

Si el rol de custodio **se constituye por conducta sobre el par (organización,
proyecto) y nunca se transmite** (pase 60), entonces una bifurcación es un
proyecto nuevo sin custodio. La pregunta operativa es: **cuando una máquina lee
un fichero de custodia, ¿de qué repositorio está hablando?** No es lo mismo que
en cuál vive.

## El caso, medido por bytes el 2026-12-22

| Fichero | Bytes | `sha256_12` | `header.url` | `repository.url` | `status` |
| --- | --- | --- | --- | --- | --- |
| `ossf/scorecard` → `security-insights.yml` | 8.544 | `37258345be78` | `…/ossf/scorecard/…` | `github.com/ossf/scorecard` | `active` |
| `ydnmu/scorecard` → `security-insights.yml` | 8.564 | `aa0d65481ddd` | **`…/ossf/scorecard/…`** | **`github.com/ossf/scorecard`** | **`active`** |

**Única diferencia: 20 bytes**, dentro de un párrafo del modelo de amenazas
(`…, and scorecard-attestor: a`). **Ningún identificador de custodia cambia.**
Una máquina que lee el segundo aprende que `ossf/scorecard` está `active`; de
`ydnmu/scorecard` no aprende nada. Y `ydnmu/scorecard` reporta `fork: false` en
la API: **no es un fork de git, es una COPIA DESPRENDIDA.**

## Uso

```bash
python3 -I linaje_test.py     # 21 comprobaciones contra los bytes de fixtures/
```

`linaje.sujeto_de_la_declaracion(repo_anfitrion, doc)` devuelve `propio`,
`ajeno` o `mudo`. **`ajeno` es el defecto de la Puerta 35**: la declaración es
del padre y el lector la atribuirá al hijo.

## Lo que el propio artefacto corrigió

`primer_acto_de_custodia()` devolvía `header.last-reviewed`, que su propia
*docstring* excluía por ser **fecha del documento y no del acto**. La prueba lo
cazó, y **se arregló el código, no la prueba** (`61-L8`). El dato que destapó es
mejor que el error: la copia declara `last-reviewed: 2026-10-08`, es decir
**declara haber sido revisada por quien revisó otro repositorio**.

## Las dos tablas de estado publicadas, y su intersección

- `ossf/security-insights` → `#Repository.status`, **8 valores** (`spec/schema.cue:362`,
  19.069 B): `active · abandoned · concept · inactive · moved · suspended ·
  unsupported · WIP`. Vocabulario importado de `repostatus.org`
  (`jantman/repostatus.org`, ★194, **CC-BY-SA-4.0**).
- `SAP/fork-metadata-standard` → `fork.upstream_sync.status`, **3 valores**
  (8.115 B, Apache-2.0): `actively-synchronized · one-time-fork · abandoned`.

**Intersección medida: `('abandoned',)` — UN token.** Dos especificaciones
publicadas en 2025-2026, las dos modelan el abandono, y no se pueden unir.
