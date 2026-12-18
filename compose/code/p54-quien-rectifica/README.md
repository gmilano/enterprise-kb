---
industry: enterprise
region: Global
updated: 2026-12-15
---

# `p54-quien-rectifica` — Puerta 28: la LEGITIMACIÓN para rectificar

Arnés del **quincuagesimocuarto pase** (2026-12-15). Tres instrumentos, **29 aserciones**,
`exit 0`, **cero dependencias de terceros** y **cero código de terceros ejecutado** (19.º
pase consecutivo, es política de esta casa).

```
python3 -I standing.py
```

## 1. `normalise_legal_text()` — y por qué su cuarta corrección está detrás de una bandera

Normaliza un espejo de texto legal para compararlo con otro. Lleva las cuatro correcciones
que hicieron falta para comparar ocho espejos del art. 73 del AI Act:

| # | Corrección | Por defecto |
| --- | --- | --- |
| 1 | **Restaurar la frontera de palabra** que el enlace markdown llevaba, ANTES de quitarlo. Un stripper ingenuo suelda `referred to in[Article 3](…)` en `referred to inArticle 3`. | ✅ activa |
| 2 | Quitar el espacio que la corrección 1 deja ante puntuación de cierre. | ✅ activa |
| 3 | Recorte del *caption* estructural (`SECTION 3 Enforcement`) por ANCLAJE, no por longitud. | ✅ activa |
| 4 | Quitar el espacio ante paréntesis de subapartado (`Article 77 (1)`). | 🔴 **DESACTIVADA** |

🔴 **La cuarta cierra el último byte y DAÑA el texto oficial:** convierte `point (49)(b)` en
`point(49)(b)`, **en todos los espejos por igual**. Está detrás de
`strip_subpoint_space=True` para que cualquiera pueda reproducir el falso 5/5 y ver el
mecanismo.

> 🥇 **La convergencia es INVARIANTE BAJO DAÑO APLICADO UNIFORMEMENTE.** Un defecto del
> normalizador que golpea a todas las entradas del mismo modo no reduce la convergencia:
> **la fabrica.** La serie de este pase, sobre un corpus que nunca cambió, fue
> **3/5 → 4/5 → 4/5 → 4/5 → 5/5**.

**Resultado honesto** (correcciones 1-3): de ocho espejos, cinco traen el art. 73 completo y
**4 de 5 son idénticos byte a byte** (`sha256₁₂ df36d63fb3ba`, 4.014 B). El quinto difiere en
**2 bytes sobre 4.014 = 99,95 %**, los dos introducidos por su propio *scraper*.
⇒ **`2053-G1` cerrado.**

🔧 **Control negativo obligatorio desde este pase:** `assert 'point (49)(b)' in honest` — una
cadena canónica que el normalizador **no debe alterar**. Ningún informe de convergencia de
esta KB se publica sin él.

🔴 **Y `convergence_report()` descarta los espejos truncados:** un fragmento que coincide
consigo mismo no es convergencia. Se exige el numeral 11.

## 2. `classify_licence_probe()` — la sonda de licencia de CUATRO estados

`energy`/`T381` la hizo de tres. Este pase añade el cuarto:

| Estado | Significa | Dirección del error si se ignora |
| --- | --- | --- |
| `FOUND_GRANT` | hay fichero y concede | — |
| 🔴 `FOUND_BUT_NOT_A_GRANT` | **hay `LICENSE` y NO concede nada** (contiene procedencia) | **OPTIMISTA**: publicas sobre corpus no concedido |
| `NOT_FOUND` | no hay fichero | — |
| `NOT_COPYRIGHTABLE` | el contenido está fuera del derecho de autor (acto oficial) | **PESIMISTA**: descartas el corpus más libre |

Medido en vivo: `lexifina/european-union-law` tiene `LICENSE` y ese fichero declara
**procedencia** («*acts of the European Union as published by the Publications Office … in
EUR-Lex and its Cellar repository*»), no concesión. GitHub lo lee bien y reporta
`NOASSERTION`; una sonda de dos estados lo lee mal y reporta «licenciado».

## 3. `standing_matrix()` — quién, por cuenta de quién, ante quién, con qué reloj

Cinco regímenes medidos. El método que paga el proyecto es
**`blocks_on_authorisation_artefact()`**: ¿va la prueba de poderes **dentro** del mismo
plazo? Si sí, el artefacto de autorización es **ruta crítica**, no adjunto.

- **EMEA / art. 73**: `provider`, o «*where applicable*» el `deployer`. **Ningún apoderado.**
- **EMEA / art. 22**: el representante **no puede informar incidentes** (`report` ×0). Su
  única obligación de corrección, (e), recae sobre el **asiento registral**. Su único acto
  autónomo es **`terminate_mandate(motivo)`** → al regulador (art. 22(4)).
- **North America / EDGAR**: el *registrant* bajo su propio CIK; el *filing agent* se acredita
  **ex ante** (Form ID). 🔴 **La sucesión no es rectificación: es otro formulario**
  (`8-K12B` / `8-K12G3`) ⇒ `succession_traceable = False`.
- **LATAM / Res. CD/ANPD 15/2024**: 🥇 **la única que exige la prueba de poderes DENTRO del
  plazo** (§ 5.º y § 6.º, 3 días hábiles / 6 para pequeño porte).
- **APAC / MAS SG**: sin reloj de IA — **el regulador declinó crearlo**, declarado y fechado.

## Autocrítica registrada en el propio fichero

🔴 **El arnés pilló a su autor** poniendo la cuarta corrección como corrección **por
defecto**, *mientras redactaba el aviso de no ponerla nunca*. La aserción
`assert 'point (49)(b)' in honest` falló en la primera ejecución. Segundo pase consecutivo en
que el defecto aparece en un recuento o un normalizador del autor, y no en código ajeno.
