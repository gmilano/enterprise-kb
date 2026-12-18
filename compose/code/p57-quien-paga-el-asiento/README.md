---
industry: enterprise
region: Global
updated: 2026-12-18
---

# Pase 57 — Puerta 31: ¿quién paga el asiento falso?

Dos módulos sin dependencias y una batería de aserciones que los cubre.

```
python3 -I p57_test.py      # PASS=39 FAIL=0
```

## `sancion.py` — la cuantía y el buzón

Modela los seis regímenes sancionadores que el pase 57 midió y, sobre ellos, el
hallazgo de la puerta: **la cifra existe y el punto de notificación desaparece
con el mismo acto que genera la infracción.**

| Régimen | Artículo | Cuantía | Selector |
|---|---|---|---|
| AI Act, representante | **99(4)(b)** | 15 M € / 3 % mundial | el **mayor**; **invertido** para pyme y *small mid-cap* por el art. 99(6) |
| AI Act, prácticas prohibidas | 99(3) / art. 5 | 35 M € / 7 % mundial | el mayor |
| CRA, representante | **64(3)** (arts. 18-23) | 10 M € / 2 % mundial | el mayor · 🥇 **exime al *open-source steward*** |
| CRA, vulnerabilidades | 64(2) / art. 14 | 15 M € / 2,5 % mundial | el mayor · misma exención |
| Corea, AI Basic Act | 43 | **30 M KRW** | **fija** |
| Brasil, LGPD | 52 | **2 % nacional**, tope **R$ 50 M**/infracción | sin suelo fijo |
| North America | — | **no hay figura ⇒ no hay multa** | — |

`terminar_mandato()` aplica el art. 22(4) y deja el estado que contesta la
puerta: el **destinatario sigue existiendo** (el proveedor, y el ex-representante
en tanto que `operator`), pero **`punto_de_notificacion_en_la_union()` devuelve
`None`**. ⇒ **No es «nadie paga»: es «cobrar exige cooperación internacional».**
Ese matiz es la corrección del mecanismo `M1` del sobre, que iba declarado
perdible y se puntuó **partido**.

## `mudanzas.py` — clasificador de gobernanza (Receta 174)

`clasificar_mudanza(viejo, nuevo)` → `eponima` · `fundacion` · `cold-storage` ·
`renombre` · `desconocida`, y `construir_encima(clase)` devuelve `False` sólo
para el ocaso. Las clases salen de las 12 mudanzas medidas en el pase 57.

## 🔴 Lo que las aserciones cazaron antes de publicar nada

**Dos defectos, los dos en código mío, los dos en la primera ejecución:**

1. **`sancion.py` reventaba con Brasil.** `max(self.fijo, pct)` con `fijo=None`
   lanza `TypeError`: la LGPD **no tiene suelo fijo**, sólo porcentaje y tope por
   infracción. Mi modelo daba por hecho que todo tramo tiene las dos piezas.
   📌 *El régimen que no copió la forma europea es justamente el que rompe un
   modelo escrito pensando en Europa.*
2. **`mudanzas.py` clasificaba `ossf/gemara` → `gemaraproj/gemara` como
   «fundación».** Causa: el token **`proj`** estaba en la lista de fundaciones y
   **`gemaraproj` lo contiene como SUBCADENA** — `gemaraproj` es el nombre del
   propio proyecto más un sufijo, es decir **graduación epónima, lo contrario**.
   🥇 **Es otra instancia de la especie que esta flota lleva registrando desde
   `retail` 60: una subcadena sin anclar a palabra.** Corregido por dos vías: se
   quitó el token contaminante y se comprueba la eponimia **en los dos sentidos**
   (`nn.startswith(no)` y `no.startswith(nn)`).

📌 **La moraleja de método, que es la razón de que estos ficheros existan: las dos
veces el error estaba en la dirección de PUBLICAR UN DATO FALSO, no de fallar
ruidosamente.** Sin la batería, el pase habría publicado a Brasil con una excepción
y a `gemara` en la clase equivocada — y la clase equivocada es justo la que decide
si se le dice a un cliente que construya encima.

## ⚠️ Grado de fuente

**Todas las cifras son SECUNDARIAS** (despachos, mesa de ayuda de la Comisión,
prensa especializada). `eur-lex.europa.eu` responde `connect_rejected` por política
de red desde esta sesión — **23.º pase consecutivo sin host normativo primario**.
Lo único de primera mano aquí son **los datos de repositorio**, medidos contra
`search/repositories` el 2026-12-18.
