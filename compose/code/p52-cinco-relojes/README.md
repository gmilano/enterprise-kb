---
industry: enterprise
region: Global
updated: 2026-12-12
---

# `p52-cinco-relojes` — arnés de la Puerta 26 (pase 52, 2026-12-12)

Banco de aserciones del deber de **notificar un incidente grave**. Offline, sin
dependencias, exit `0`.

```
python3 -I incident_clocks_test.py      # PASS=85 FAIL=0
```

## Qué afirma

Que todo plazo de notificación se parsea a **CINCO** campos y que dos plazos no
se comparan si no coinciden en los **cuatro últimos**:

```
(número, unidad, dirección, hecho_generador, sujeto)
```

Los cuatro primeros son la regla heredada de `energy` (pase 48). **El quinto es
aportación de este pase**, medido en LATAM: la Resolución CD/ANPD 15/2024 de
Brasil **duplica** el plazo para agentes de tratamiento de pequeño porte, así
que la longitud del plazo depende de **quién eres**.

## Puertas

| Función | Qué impide |
| --- | --- |
| `comparable()` / `tighter()` | Comparar 4 días **hábiles** con 15 **naturales**, o «tras tomar conocimiento» con «tras determinar la materialidad». **Lanza** en vez de devolver un número. |
| `trigger_census()` | Creerse que hay un disparador. Hay **siete**. |
| `collapses_to_single_t0()` | Tratar N regímenes como desplazamientos de un `t0` único — exactamente lo que hace el «difusor de 5 relojes». |
| `dora_initial_due()` | El doble disparador de DORA, con el caso de clasificación tardía, devolviendo **(vencimiento, motivo)** porque el motivo es lo que se audita. |
| `add_business_days()` | Contar días naturales donde la norma dice hábiles. 4 hábiles desde el viernes 11-dic-2026 = **jueves 17**, no martes 15. |
| `add_months()` | El bug de `energy` `T348`: un conteo **truncado** de meses deja pasar un retraso real. |
| `due_date()` | Perder el **signo**: un plazo `before` vence antes del hecho. En este plano los 14 son `after`, y la puerta se conserva y se afirma con un caso sintético para que el día que aparezca un `before` no pase inadvertido. |
| `scaled_for_subject()` | Aplicar el plazo general a un obligado que tiene el doble. |
| `covers_aggravated()` | Vender cobertura del art. 73 implementando sólo el plazo general. **Cero de seis repos medidos cubren el de fallecimiento.** |
| `licence_text_is_complete()` | Creerse un `spdx_id` que dice `MIT` sobre un cuerpo **vaciado** de 214 B. |
| `vendorable()` | Empotrar AGPL, Elastic o **CC BY 4.0 sobre código**. |
| `is_hex_token()` | Fiarse del recuento de un acrónimo hexadecimal: **`EBA` lo es**; `DORA`, `NIS2`, `CERT`, `CSIRT`, `ANPD`, `MAS` y `METI` no — comprobado, no supuesto. |
| `probe_is_discriminating()` | Publicar como verificación una sonda que responde **lo mismo a todo**: `curl -sI` a `github.com` dio `403` a 15 repos reales **y** al control inventado. |
| `holidays_unmodelled()` | Fingir un calendario de festivos que no se ha medido. |

## Lo que este directorio NO contiene

**Ni un byte de los seis repos clonados.** Guarda **hechos de plazo** —número,
unidad, dirección, disparador, sujeto— que son hechos sobre normas públicas, no
expresión de programa ajeno. La única transcripción es el cuerpo mutilado de
214 B de `ToolOracle/incidentoracle`, y está porque **es el objeto de una
aserción**: son las dos frases que sobreviven a la mutilación, citadas como
prueba del hecho.

## El `FAIL` que encontró su propio autor

Primera ejecución: `PASS=84 FAIL=1`. La aserción que falló era **mía**, no del
código: afirmé **ocho** hechos generadores distintos y el censo da **siete**. El
número equivocado iba camino de la prosa de esta KB como titular del pase.

⚠️ **Purga `__pycache__` antes de `git add`**: correr el banco lo regenera.
