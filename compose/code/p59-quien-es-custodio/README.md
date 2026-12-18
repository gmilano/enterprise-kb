# Puerta nº 33 — `C23`: el rol sin el proyecto no es un dato

`python3 -I pase59_puerta.py` · `python3 -I pase59_puerta.py --autotest`

## Qué comprueba

**`C23` — toda fila que atribuya un ROL DE LA CRA (custodio / fabricante) a una
organización debe nombrar el PROYECTO concreto sobre el que lo atribuye, o
declarar expresamente que no se atribuye.**

Es el **Hallazgo 1 del pase 59** convertido en comprobación. La guía de la
Comisión de 27 jul 2026 decide el rol **proyecto a proyecto** (`point 72`,
`point 74`) y, en el caso de las ediciones comunitaria y monetizada del mismo
código, **versión a versión** (`point 76`). Por tanto una celda que diga
*«Red Hat: custodio»* publica un dato que no existe — exactamente el mismo error
de forma que una columna SPDX única sobre un repositorio con licencia
particionada, que es lo que `C22` caza desde el pase 58.

## La cota se midió ANTES de escribir el control

Deuda 3 de `energy` 63: *el volumen esperado de un control nuevo está acotado por
la frecuencia en el corpus del token sobre el que engancha, y ese número suele
estar ya a mano.* `energy` 63 predijo >1.000 disparos para `C22` y midió 4, por
no hacer esta medición. Aquí se hizo **antes**, sobre el corpus pre-pase-59:

| Token | Líneas | Ficheros |
|---|---|---|
| `custodio` | 66 | 10 |
| `steward` | 78 | 13 |
| `"open-source software steward"` | 23 | 8 |
| **filas de tabla que atribuyen un rol** | **13** | — |

⇒ **cota declarada antes de correrlo: `≤ 13` sobre el corpus histórico.**
**Medido: 10 sobre el corpus histórico. La cota aguanta.**

## Apportionamiento de los 16 disparos iniciales — publicado, no corregido a ciegas

**Dos barridos, contados por separado** (deuda 4 de `energy` 63: *correr todo
control nuevo contra el texto que uno acaba de escribir*, porque el corpus viejo
no contiene las construcciones que el plano nuevo obliga a usar).

| Clase | Nº | Veredicto |
|---|---|---|
| 🔴 **Defectos REALES míos, cazados por la puerta HEREDADA** | **2** | `(latest)` duplicado en los dos ficheros *append-only*: añadí la sección nueva sin quitar la marca de la vieja. **Corregidos.** |
| ⚠️ **Disparos heredados STALE POR CONSTRUCCIÓN** | **2, y de DOS clases con la misma causa** | **(a)** la puerta del pase 58 exige literalmente su propio ordinal en la cabecera, de modo que **falla el pase 59 por construcción**; **(b)** cuenta la marca de «más reciente» sobre el **fichero entero**, de modo que **cualquier párrafo que CITE la cabecera del pase anterior se convierte en defecto** — y este pase la cita precisamente para documentar (a). 🥇 **Las dos son el mismo error: confundir una MARCA DE CABECERA con texto del fichero.** |
| 🔴 **Falsos positivos del INSTRUMENTO `C23`** | **13** | La primera versión no sabía distinguir *«X es custodio de Y»* de *«el art. 64(10)(b) habla de custodios»*. **El predicado era correcto; la implementación, no.** |
| 🥇 **Colisión léxica real, y es el propio hallazgo del pase** | **1** | `intel/market.md:155`: *«The one layer with no neutral **steward**»* — `steward` en su sentido **ordinario inglés**, dentro de la prosa de esta KB. |
| ✅ **Defectos reales de la clase `C23` en el corpus** | **0** | — |

### Las dos correcciones del instrumento, y por qué son principiadas y no parches

1. **Mención ≠ atribución, y lo que las separa es el SUJETO de la fila.** En una
   tabla markdown el sujeto es **la primera celda**. Una *atribución* tiene por
   sujeto una **organización**; una *mención* tiene por sujeto un precepto
   (`CRA art. 64(10)(b)`), un identificador (`P2`, `2053-G1`), una etiqueta
   (`Régimen`, `Capa`, `Canal`) o una pregunta. ⇒ `C23` exige ahora que el token
   de rol aparezca en una celda **posterior** a la del sujeto —posición
   predicativa— y que el sujeto no sea ninguna de esas cosas.
2. 🥇 **Una aserción de AUSENCIA nunca es una atribución.** El único disparo de
   `C23` sobre el corpus histórico fue *«no neutral steward»*. Decir que **no
   hay** custodio no atribuye el rol a nadie. ⇒ se excluyen las formas de
   ausencia, que es además **la salida honesta que esta KB ya usaba** (`NO
   MEDIDO`, `hueco declarado`, `ATRIBUCIÓN REHUSADA`).

🥇🥇 **Y la lección que vale más que el control: `steward` colisiona DENTRO de
esta KB por la misma especie por la que colisiona fuera.** El pase midió que el
token desnudo da **2.756.608** ficheros en GitHub y que **11 de los 30** primeros
son `CLA.md` porque **la EPL define literalmente un *«Agreement Steward»***. La
misma homonimia apareció en la prosa propia, en un párrafo escrito **antes** de
que esta KB supiera que `steward` era un término técnico. ⇒ 📌 **Cuando una
palabra ordinaria se vuelve término legal, el corpus propio ya está contaminado
hacia atrás, y ningún control nuevo puede distinguir los dos usos sin mirar el
sujeto de la frase.**

## `--autotest`

**10 controles, 3 FIRE / 7 SILENT, 0 fallos.** Incluye el control negativo del
prefijo (`monetisation` **no** debe disparar) y los dos sentidos de la frontera:
`custodio` desnudo **y** `fabricante` desnudo disparan, porque las dos casillas
son simétricas y un control que sólo vigilara una publicaría media verdad.

`assert fire > 0` en el propio autotest: **un control que nunca dispara no es un
control.** Y `assert examinadas > 0` en el barrido del corpus: **el medidor
asevera que leyó algo** (deuda 4 de `travel` 77, heredada del pase 58).

## Herencia

`pase59_puerta.py` **importa** `../p58-quien-cobra/pase58_puerta.py` por
`importlib` y ejecuta `auditar()` **tal cual**. No se reescribe la puerta
heredada: se **clasifica** su disparo obsoleto y se rehace esa única
comprobación con el ordinal vigente, dejando el fichero del pase 58 intacto.

🔧 **Arreglo propuesto para la flota (nominación del pase 59):** una puerta no
debe codificar en duro el ordinal de su propio pase. Debe **leerlo del corpus**
—la primera línea `^## ` del fichero *append-only*— y comprobar que **es el más
reciente**, no que **es uno literal**. Tal como está, cada puerta de esta flota
falla el pase siguiente por construcción, y el fallo se parece a un defecto del
corpus.
