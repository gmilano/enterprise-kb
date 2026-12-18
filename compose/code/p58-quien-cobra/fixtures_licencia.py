"""Fragmentos LITERALES de ficheros de licencia, leidos por bytes el 2026-12-18.

Cada constante dice su repositorio, su RAMA POR DEFECTO MEDIDA (no supuesta) y
la ruta. Son fragmentos y no ficheros enteros a proposito: lo que este pase
necesita probar es DONDE cae la primera linea que nombra una familia y que
senales de particion lleva el texto, y para eso basta la cabecera.

🔴 La rama importa: `odoo/odoo` tiene rama por defecto `20.0`, y
`raw.githubusercontent.com/odoo/odoo/main/LICENSE` devuelve `404`. Un lector que
suponga `main` concluye "sin licencia" sobre el ERP abierto mas usado del mundo.
"""

# odoo/odoo, rama 20.0, LICENSE (43.529 B). Linea 1 VACIA; nombra en la 4.
ODOO_20 = """
Odoo Community Edition License v1.0

Odoo is published under the GNU LESSER GENERAL PUBLIC LICENSE, Version 3
as published by the Free Software Foundation.
"""

# twentyhq/twenty, rama main, LICENSE (39.965 B). Linea 1 VACIA; la excepcion
# del art. 7 ocupa las primeras decenas de lineas y la AGPL se nombra despues.
TWENTY = "\n" + "-" * 75 + """

              ADDITIONAL PERMISSION UNDER AGPLv3 SECTION 7
                     (Twenty Application Exception)

As an additional permission under section 7 of the GNU Affero General
Public License v3.0, the copyright holders of Twenty grant you the
following rights:

1. Definitions.

   "Twenty" means the software made available in this repository under
   this License, excluding any files marked with
   /* @license Enterprise */.
""" + "\n" * 40 + """
                    GNU AFFERO GENERAL PUBLIC LICENSE
                       Version 3, 19 November 2007
"""

# crewAIInc/crewAI, rama main, LICENSE (1.055 B). NINGUNA linea nombra familia.
CREWAI = """Copyright (c) 2025 crewAI, Inc.

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:
"""

# microsoft/autogen, rama main, LICENSE (18.650 B) -> licencia de DOCUMENTO.
AUTOGEN_DOCS = """Attribution 4.0 International

=======================================================================

Creative Commons Corporation ("Creative Commons") is not a law firm and
does not provide legal services or legal advice.
"""

# microsoft/autogen, rama main, LICENSE-CODE (1.141 B) -> licencia de CODIGO.
AUTOGEN_CODE = """    MIT License

    Copyright (c) Microsoft Corporation.

    Permission is hereby granted, free of charge, to any person obtaining a copy
    of this software and associated documentation files (the "Software"), to deal
    in the Software without restriction
"""

# Significant-Gravitas/AutoGPT, rama master, LICENSE (8.542 B).
AUTOGPT = """All portions of this repository are under one of two licenses.

- Everything inside the autogpt_platform folder is under the Polyform Shield License.
- Everything outside the autogpt_platform folder is under the MIT License.

More info:

**Polyform Shield License:**
Code and content within the `autogpt_platform` folder is licensed under the Polyform Shield License.
"""

# modelcontextprotocol/servers, rama main, LICENSE (12.227 B).
MCP_SERVERS = """The MCP project is undergoing a licensing transition from the MIT License to the Apache License, Version 2.0 ("Apache-2.0"). All new code and specification contributions to the project are licensed under Apache-2.0. Documentation contributions (excluding specifications) are licensed under CC-BY-4.0.

Contributions for which relicensing consent has been obtained are licensed under Apache-2.0. Contributions made by authors who originally licensed their work under the MIT License and who have not yet granted explicit permission to relicense remain licensed under the MIT License.

No rights beyond those granted by the applicable original license are conveyed for such contributions.
"""

# langfuse/langfuse, rama main, LICENSE (1.646 B). 🔴 El titular del copyright
# es ClickHouse, Inc. -- el fichero de licencia es un sensor de ADQUISICION.
LANGFUSE = """Copyright (c) 2023-2026 ClickHouse, Inc.

Portions of this software are licensed as follows:

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction
"""

# Arize-ai/phoenix, rama main, LICENSE (3.794 B).
PHOENIX = """Elastic License 2.0 (ELv2)

**Acceptance** By using the software, you agree to all of the terms and
conditions below.
"""

# el1ght/aulite, rama main, LICENSE.md (3.483 B).
AULITE = """# Business Source License 1.1

**Parameters**

- **Licensor:** Aulite Technologies
"""

# NVIDIA-NeMo/Guardrails, rama develop, LICENSE.md (654 B). Insignia NOASSERTION.
NEMO = """SPDX-FileCopyrightText: Copyright (c) 2023 NVIDIA CORPORATION & AFFILIATES.
SPDX-License-Identifier: Apache-2.0

Licensed under the Apache License, Version 2.0 (the "License");
you may not use this file except in compliance with the License.
"""

# orcwg/cra-hub, rama main, LICENSE.md (13.277 B).
ORCWG = """# Creative Commons Attribution 4.0 International

## Creative Commons Attribution 4.0 International
"""

# mcekikj/eu-ai-act-knowledge-graph, rama main, LICENSE (1.658 B).
# MIT con EXCLUSION DE AMBITO declarada en el propio fichero.
VAULT_MIT = """MIT License

Copyright (c) 2026 Miodrag Cekikj

Permission is hereby granted, free of charge, to any person obtaining a copy

---

The MIT license above covers the tooling in `tools/` and the editorial content
generated by it (concept summaries, actor roles, evidence expectations, indexes,
and the graph schema).

It does NOT cover the verbatim text of Regulation (EU) 2024/1689 reproduced in
`EU-AI-Act-Vault/`. That text is (c) European Union, reproduced from EUR-Lex.
"""

# Control negativo heredado de `travel` 77: la GPL-3.0 NOMBRA a la AGPL en su
# seccion 13. Un sondeo de subcadena sobre el blob entero lee AGPL; la primera
# linea que NOMBRA lee GPL, que es lo correcto.
GPL3_CON_SECCION_13 = """                    GNU GENERAL PUBLIC LICENSE
                       Version 3, 29 June 2007

  13. Use with the GNU Affero General Public License.

  Notwithstanding any other provision of this License, you have permission to
link or combine any covered work with a work licensed under version 3 of the
GNU Affero General Public License into a single combined work.
"""
