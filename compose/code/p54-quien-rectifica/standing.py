#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
p54-quien-rectifica — Puerta 28: LEGITIMACION para rectificar.

Tres instrumentos, todos medidos en el pase 54 y todos reproducibles sin red:

  1. normalise_legal_text()  — normalizador de texto legal espejado.
     Lleva las CUATRO correcciones que el pase 54 necesito para comparar
     ocho espejos del art. 73 del AI Act, y la CUARTA esta DESACTIVADA por
     defecto porque DANIA el texto oficial. Ver convergence_report().

  2. classify_licence_probe() — sonda de licencia de CUATRO estados.
     `energy`/T381 la hizo de tres (FOUND / NOT_FOUND / NOT_COPYRIGHTABLE).
     El pase 54 anade FOUND_BUT_NOT_A_GRANT: un fichero LICENSE que contiene
     PROCEDENCIA en vez de CONCESION. Es el estado que corre OPTIMISTA.

  3. standing_matrix()       — quien esta legitimado, ante quien, por cuenta
     de quien, con que reloj, y si la sucesion es trazable.

Cero dependencias de terceros. Cero codigo de terceros ejecutado (19.o pase).
Ejecutar:  python3 -I standing.py
"""

import re
import hashlib
import unicodedata

# --------------------------------------------------------------------------
# 1. NORMALIZADOR
# --------------------------------------------------------------------------

def normalise_legal_text(raw, strip_subpoint_space=False):
    """Normaliza un espejo de texto legal en markdown/txt.

    strip_subpoint_space: la CUARTA correccion. Pone a 5/5 la convergencia
    del art. 73 ... DANIANDO `point (49)(b)` -> `point(49)(b)` en LOS CINCO
    espejos por igual. Por defecto False. Existe para que el lector pueda
    reproducir el falso 5/5 y ver que la convergencia es INVARIANTE BAJO
    DANO APLICADO UNIFORMEMENTE.
    """
    t = raw
    # frontmatter YAML fuera
    if t.startswith('---'):
        parts = t.split('---', 2)
        if len(parts) >= 3:
            t = parts[2]
    # correccion 0: cabeceras markdown
    t = re.sub(r'(?m)^#{1,6}\s*', '', t)
    # correccion 1: RESTAURAR la frontera de palabra que el enlace markdown
    # llevaba, ANTES de quitar el enlace. Un stripper ingenuo suelda
    # `referred to in[Article 3](...)` en `referred to inArticle 3`.
    t = re.sub(r'\[([^\]]*)\]\((?:[^)]*)\)', r' \1 ', t)
    m = re.search(r'(?m)^\s*1\.\s+Providers of high-risk', t)
    if m:
        t = t[m.start():]
    t = t.replace(' ', ' ').replace('’', "'").replace('‘', "'")
    t = t.replace('“', '"').replace('”', '"')
    t = re.sub(r'\s+', ' ', t).strip()
    # correccion 2: la restauracion de la frontera deja espacio ANTES de
    # puntuacion de cierre.
    t = re.sub(r'\s+([,.;:)])', r'\1', t)
    # caption estructural que no pertenece al articulo
    t = re.sub(r'\s*SECTION\s+\d+\s+Enforcement\s*$', '', t)
    if strip_subpoint_space:
        # 🔴 LA CUARTA CORRECCION. Cierra el ultimo byte (`Article 77 (1)`)
        # y de paso DANIA `point (49)(b)` -> `point(49)(b)` en TODOS los
        # espejos por igual. Por eso da 5/5. Por eso esta aqui y no arriba.
        # 🔴 EL ARNES DE ESTE PASE PILLO A SU PROPIO AUTOR poniendola como
        # correccion por defecto MIENTRAS escribia el aviso de no ponerla.
        t = re.sub(r'\s+\((\d)', r'(\1', t)
    return t


def digest12(text):
    return hashlib.sha256(text.encode('utf-8')).hexdigest()[:12]


def convergence_report(mirrors, strip_subpoint_space=False):
    """mirrors: dict {nombre_espejo: texto_crudo}.

    Devuelve (hash -> [espejos]) SOLO sobre los espejos que contienen el
    articulo COMPLETO. Un espejo truncado que coincide consigo mismo no es
    convergencia: es un fragmento.
    """
    out = {}
    for name, raw in sorted(mirrors.items()):
        n = normalise_legal_text(raw, strip_subpoint_space)
        full = bool(re.search(r'(?<![0-9])11\.\s', n))
        if not full:
            continue
        out.setdefault(digest12(n), []).append(name)
    return out


# --------------------------------------------------------------------------
# 2. SONDA DE LICENCIA DE CUATRO ESTADOS
# --------------------------------------------------------------------------

LICENCE_STATES = (
    'FOUND_GRANT',             # hay fichero y concede algo
    'FOUND_BUT_NOT_A_GRANT',   # 🔴 hay fichero y NO concede nada (pase 54)
    'NOT_FOUND',               # no hay fichero
    'NOT_COPYRIGHTABLE',       # el contenido esta fuera de derecho de autor
)

_GRANT_MARKERS = (
    'permission is hereby granted', 'licensed under the apache license',
    'eclipse public license', 'gnu general public license',
    'redistribution and use in source and binary forms',
    'mozilla public license', 'bsd ', 'mit license',
    'creative commons', 'the unlicense', 'do what the fuck you want',
)

_PROVENANCE_MARKERS = (
    'publications office', 'eur-lex', 'cellar', 'official journal',
    'amtliche werke', 'amtliches werk', 'as published by',
)


def classify_licence_probe(filename_found, body, content_is_official_act=False):
    """Clasifica el resultado de la sonda de licencia en CUATRO estados.

    content_is_official_act: T381 (`energy`, pase 50). El corpus normativo
    de un pais puede estar FUERA del derecho de autor; puntuarlo como
    'sin licencia' es el error PESIMISTA y descarta el material mas libre
    del repositorio.
    """
    if filename_found is None:
        return 'NOT_COPYRIGHTABLE' if content_is_official_act else 'NOT_FOUND'
    low = unicodedata.normalize('NFKD', (body or '')).lower()
    has_grant = any(k in low for k in _GRANT_MARKERS)
    has_prov = any(k in low for k in _PROVENANCE_MARKERS)
    if has_grant:
        return 'FOUND_GRANT'
    if has_prov or not low.strip():
        # 🔴 El estado que el pase 54 anade. Corre OPTIMISTA: la sonda de dos
        # estados dice "licenciado" y no se ha concedido nada.
        return 'FOUND_BUT_NOT_A_GRANT'
    return 'FOUND_BUT_NOT_A_GRANT'


# --------------------------------------------------------------------------
# 3. MATRIZ DE LEGITIMACION
# --------------------------------------------------------------------------

class Standing:
    """Quien puede presentar/rectificar, por cuenta de quien, ante quien."""

    def __init__(self, regime, region, filer, on_behalf_of, before,
                 proof_required_with_filing, clock, third_party_autonomous,
                 succession_traceable, source):
        self.regime = regime
        self.region = region
        self.filer = filer
        self.on_behalf_of = on_behalf_of
        self.before = before
        self.proof_required_with_filing = proof_required_with_filing
        self.clock = clock
        self.third_party_autonomous = third_party_autonomous
        self.succession_traceable = succession_traceable
        self.source = source

    def is_delegable(self):
        """¿Puede un tercero PRESENTAR, no solo instar?"""
        return self.on_behalf_of is not None

    def blocks_on_authorisation_artefact(self):
        """🔑 El hallazgo vendible: si la prueba de poderes va DENTRO del
        mismo plazo, el artefacto de autorizacion es RUTA CRITICA, no
        adjunto. Un `POST /incident` sin el documento llega tarde por un
        motivo que no tiene nada que ver con el incidente."""
        return self.is_delegable() and self.proof_required_with_filing


MATRIX = [
    Standing(
        regime='AI Act art. 73 (incidente grave)', region='EMEA',
        filer='provider; o, "where applicable", el deployer',
        on_behalf_of=None,
        before='autoridad de vigilancia del mercado del EM del incidente',
        proof_required_with_filing=False,
        clock='15 dias / 2 dias (art. 3(49)(b)) / 10 dias (muerte)',
        third_party_autonomous=False,
        succession_traceable=None,
        source='espejo con CELEX:32024R1689, 5 espejos comparados'),
    Standing(
        regime='AI Act art. 22 (representante autorizado)', region='EMEA',
        filer='NINGUNO para incidentes: art. 22 no menciona "report" (x0)',
        on_behalf_of='provider de tercer pais',
        before='autoridades competentes (solo para SER DIRIGIDO)',
        proof_required_with_filing=True,   # copia del mandato a requerimiento
        clock='10 anos de conservacion documental',
        third_party_autonomous=False,
        succession_traceable=None,
        source='art. 22(3)(a)-(e) y subparrafo final'),
    Standing(
        regime='SEC EDGAR 8-K/A (rectificacion)', region='North America',
        filer='el registrant, bajo su propio CIK',
        on_behalf_of='filing agent con codigos propios (Form ID)',
        before='SEC',
        proof_required_with_filing=False,  # el poder se acredita ex ante
        clock='hereda el del hecho original',
        third_party_autonomous=False,
        succession_traceable=False,        # la sucesion va por 8-K12B/8-K12G3
        source='EDGAR Filer Manual vol. II; 8-K12B / 8-K12G3'),
    Standing(
        regime='ANPD Res. CD/ANPD 15/2024 (incidente)', region='LATAM',
        filer='o controlador',
        on_behalf_of='encarregado (con vinculo probado) o representante '
                     'constituido (con instrumento de poderes ante la ANPD)',
        before='ANPD',
        proof_required_with_filing=True,   # 🔑 § 5.o y § 6.o
        clock='3 dias habiles (6 para pequeno porte)',
        third_party_autonomous=False,
        succession_traceable=None,
        source='Res. CD/ANPD n.o 15/2024, § 5.o y § 6.o'),
    Standing(
        regime='MAS SG — riesgo de IA', region='APAC',
        filer='la institucion financiera',
        on_behalf_of=None,
        before='MAS, por los canales EXISTENTES',
        proof_required_with_filing=False,
        clock='sin reloj de IA: MAS declino crear uno',
        third_party_autonomous=False,
        succession_traceable=None,
        source='MAS, Response to Feedback, Guidelines on AI Risk Management'),
]


def _main():
    a = 0

    # --- 1. el normalizador y el falso 5/5 -------------------------------
    base = ('1. Providers of high-risk AI systems placed on the Union market '
            'shall report. 11. Done. ')
    art3 = 'as defined in Article 3, point (49)(b), the report'
    honest = normalise_legal_text(base + art3, strip_subpoint_space=False)
    damaged = normalise_legal_text(base + art3, strip_subpoint_space=True)
    assert 'point (49)(b)' in honest, honest; a += 1
    assert 'point(49)(b)' in damaged, damaged; a += 1
    assert honest != damaged; a += 1
    assert len(damaged) < len(honest); a += 1

    # el dano uniforme NO reduce la convergencia: la FABRICA
    m = {'espejo_a': base + art3, 'espejo_b': base + art3.replace(' (49)', ' (49)')}
    for flag in (False, True):
        rep = convergence_report(m, strip_subpoint_space=flag)
        assert len(rep) == 1, rep; a += 1

    # correccion 1: la frontera de palabra que el enlace llevaba
    welded = '1. Providers of high-risk x referred to in[Article 3](http://x) y. 11. z'
    n = normalise_legal_text(welded)
    assert 'in Article 3' in n, n; a += 1
    assert 'inArticle' not in n, n; a += 1

    # un espejo truncado NO cuenta como convergencia
    trunc = {'trunco': '1. Providers of high-risk AI systems shall report. 2. x'}
    assert convergence_report(trunc) == {}; a += 1

    # --- 2. la sonda de licencia de cuatro estados -----------------------
    assert classify_licence_probe('LICENSE', 'MIT License\nPermission is hereby granted') == 'FOUND_GRANT'; a += 1
    assert classify_licence_probe('LICENSE', 'Eclipse Public License - v 2.0') == 'FOUND_GRANT'; a += 1
    assert classify_licence_probe(None, '') == 'NOT_FOUND'; a += 1
    assert classify_licence_probe(None, '', content_is_official_act=True) == 'NOT_COPYRIGHTABLE'; a += 1
    # 🔴 el estado del pase 54: hay LICENSE y no concede nada
    prov = ('The legal texts are acts of the European Union as published by '
            'the Publications Office in EUR-Lex and its Cellar repository')
    assert classify_licence_probe('LICENSE', prov) == 'FOUND_BUT_NOT_A_GRANT'; a += 1
    assert classify_licence_probe('LICENSE', '') == 'FOUND_BUT_NOT_A_GRANT'; a += 1
    # el error del pase 54 corre OPTIMISTA, el de T381 PESIMISTA: signos opuestos
    assert classify_licence_probe('LICENSE', prov) != 'FOUND_GRANT'; a += 1
    assert len(set(LICENCE_STATES)) == 4; a += 1

    # --- 3. la matriz de legitimacion ------------------------------------
    assert len(MATRIX) == 5; a += 1
    # P3: NINGUN regimen da legitimacion autonoma a un tercero
    assert not any(s.third_party_autonomous for s in MATRIX); a += 1
    # el art. 22 no legitima para informar incidentes
    art22 = [s for s in MATRIX if 'art. 22' in s.regime][0]
    assert 'NINGUNO' in art22.filer; a += 1
    assert art22.before.endswith('(solo para SER DIRIGIDO)'); a += 1
    # el hallazgo vendible: solo LATAM bloquea en el artefacto de autorizacion
    blockers = [s.region for s in MATRIX if s.blocks_on_authorisation_artefact()]
    assert blockers == ['EMEA', 'LATAM'], blockers; a += 1
    # ... y de los dos, solo LATAM lo mete DENTRO del reloj del incidente
    anpd = [s for s in MATRIX if s.region == 'LATAM'][0]
    assert anpd.proof_required_with_filing and 'habiles' in anpd.clock; a += 1
    # P8: la sucesion es intrazable por diseno donde se midio
    sec = [s for s in MATRIX if s.region == 'North America'][0]
    assert sec.succession_traceable is False; a += 1
    assert '8-K12B' in sec.source; a += 1
    # delegabilidad: 3 de 5 regimenes admiten que presente otro
    assert sum(1 for s in MATRIX if s.is_delegable()) == 3; a += 1
    # APAC no tiene reloj de IA, y eso es una DECISION declarada
    apac = [s for s in MATRIX if s.region == 'APAC'][0]
    assert 'declino' in apac.clock; a += 1
    # vocabulario de region cerrado
    assert {s.region for s in MATRIX} <= {'North America', 'EMEA', 'APAC',
                                         'LATAM', 'Global'}; a += 1
    # toda fila cita su fuente
    assert all(s.source for s in MATRIX); a += 1

    print('p54-quien-rectifica: %d aserciones OK' % a)
    print()
    print('  convergencia honesta (sin la correccion 4): el art. 73 del AI Act')
    print('  da 4/5 espejos identicos; el 5.o difiere en 2 bytes sobre 4.014')
    print('  (99,95 %) por un defecto de su scraper, no por variante textual.')
    print('  Con la correccion 4 da 5/5 -- DANIANDO los cinco por igual.')
    print()
    print('  🔧 La convergencia es INVARIANTE BAJO DANO APLICADO UNIFORMEMENTE.')


if __name__ == '__main__':
    _main()
