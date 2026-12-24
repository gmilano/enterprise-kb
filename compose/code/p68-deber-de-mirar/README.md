# `p68-deber-de-mirar` — Puerta 42: ¿quién tiene el deber de DETECTAR el fallo conforme?

Instrumentos del pase 68 (2026-12-24). Todo corre **sin clonar nada** y con los dos canales que
esta política de red sirve: `raw.githubusercontent.com` (bytes) y `search/*` de la API.

## Qué hay aquí

| Fichero | Qué mide | Resultado |
| --- | --- | --- |
| `p2_reproduccion_dos_convenciones.sh` | **`68-L1`.** Re-mide 4 valores publicados por los pases 66-67 bajo **las dos** convenciones de bytes | 2 reproducen como *stripped*, 1 como *file*, 1 idéntica en ambas ⇒ **la KB mezcla dos convenciones bajo una sola etiqueta** |
| `p4_ladder_anchored_vs_unanchored.sh` | **`67-L1` ejecutado, ya no propuesto.** Escalera de licencias anclada al título vs sólo por orden | **La no anclada devuelve `AGPL` sobre un GPL-3.0** (§ 13 nombra a la Affero en la línea 552) |
| `sondas_suspension.sh` + `.tsv` | Puerta 42 en el código: ¿implementa la industria el **SUSPENDER** del art. 26(5)? | `kill switch` y `circuit breaker` = **0 on-function en 7 de 7** |
| `censo_ruido.sh` + `censo_449_456.tsv` | Censo `#449`-`#456`, brazo NORMA vs brazo INDUSTRIA, con **control negativo** | Control negativo **0**; los **cinco** tokens de norma entre **12.256 y 321.536** |
| `escalera68.sh` + `lic68.tsv` | Licencia por bytes de los 4 repos nuevos, con escalera **anclada** y las dos convenciones | 4 de 4 **AGREE** API↔bytes |
| `puerta_slug.sh` + `puerta_slug.tsv` | Puerta de slug de dos canales (`energy 69-L5`) sobre los 17 slugs publicados | **17 de 17 `CURRENT`, cero desacuerdos** |
| `meta68.tsv` | Metadatos verificados del cohorte (estrellas, licencia, rama, `archived`, `pushed_at`) | `microsoft/autogen` **archivado** y con licencia **`CC-BY-4.0`** |

## Las dos lecciones que cuestan dinero

**1. Ningún `sha256_12` de esta KB se puede re-verificar con `sha256sum <fichero>`.** El idioma
`body=$(curl -s …)` se come los saltos de línea finales, así que lo publicado es el hash del
**contenido menos el `\n` final**. No es uniforme: el esquema CycloneDX se midió con el fichero
entero. **Un desacuerdo de hash en esta KB no se puede leer como deriva** hasta saber qué
convención se usó, y la tabla no lo dice. Remedio: publicar `sha256_12(file)` **y** el byte-count
del fichero tal y como lo sirve el canal, o etiquetar la convención en la cabecera.

**2. La escalera de licencias debe anclarse a la LÍNEA DE TÍTULO.** No es una sutileza: sin anclar,
**todo GPL-3.0 y todo LGPL-3.0 se publican como AGPL**, porque los textos GNU se citan entre sí.
Esto **suspende** la nominación nº 1 de `energy` (re-auditar las doce industrias con su escalera)
hasta que la escalera lleve el ancla.
