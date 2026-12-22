# p63 — El deber ascendente (Puerta 37)

¿A quién se le notifica la vulnerabilidad del componente que vendorizaste?

## Qué hay aquí

- `repos.tsv` — los 21 artefactos del plano, con la licencia y **el canal por el que se midió**.
- `censo_destinatario.tsv` — los 20 componentes vendorizables del censo, con **la rama en que
  vive el fichero** (columna añadida este pase: ver `63-L2`) y la **clase de destinatario**.
- `auditoria.sh` — la puerta de higiene. **Se escribe y se corre ANTES del commit.** Asierta en
  código las convenciones que se midieron al abrir (`64-L13`: medir no basta).

## Las lecciones que esta puerta asierta

- **`63-L1`** — CycloneDX nombra al mantenedor **una sola vez y en una sola capacidad**: la de
  receptor de un aviso (`security-contact`, 1 de 43 tipos). `maintainer` no existe como tipo. La
  cadena no se rompe en el formato: se rompe en la adopción.
- **`63-L2`** — **la RAMA es un eje de fallo que ningún glob de rutas cruza.** `madler/zlib` publica
  su `SECURITY.md` en `develop`; un censo que pida `main` y `master` lo declara ausente. Primera
  sonda correcta: `git ls-remote --symref HEAD`.
- **`63-L3`** — el README resuelve la **licencia**; la enumeración resuelve la **ruta**. `64-L3`
  queda afinada.
- **`63-L4`** — un destinatario publicado puede no ser una dirección: puede ser un **salto**, una
  **plataforma ajena** o un **botón de interfaz**, y el último es inútil para quien vendorizó un
  tarball.
- **`63-L5`** — el deber ascendente es el único de 37 puertas **sin filtro de explotabilidad**.
- **`63-L6`** — primera colisión de canal entre **la lengua en que esta KB escribe** (castellano) y
  su propia sonda: `embargo` rinde catálogos `po/es.po`.
- **`63-L7`** — un sobre que acierta 11 de 13 **hay que endurecerlo, no celebrarlo**.

## Lo que NO se hizo

**0 repositorios de terceros clonados o ejecutados (36.º pase).** Se leyeron ficheros de licencia,
`SECURITY.md`, READMEs y un esquema JSON **por bytes**; nada se ejecutó. **0 acciones hacia fuera**
(43.º pase): 0 issues, 0 PRs, 0 comentarios. Nadie miraba en directo.
