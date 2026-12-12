"""
Plazos de notificacion de incidente medidos en el pase 52, con su hecho
generador. HECHOS DE PLAZO, no texto legal: nada aqui es expresion de
programa ni transcripcion de norma.

Cada entrada: (norma, numero, unidad, direccion, hecho_generador, sujeto)
"""

# EMEA
EU_AI_ACT_73_GENERAL = ("EU-AIACT-73", 15, "calendar_days", "after", "awareness", "provider")
EU_AI_ACT_73_DEATH = ("EU-AIACT-73-death", 10, "calendar_days", "after", "awareness", "provider")
EU_AI_ACT_73_WIDESPREAD = ("EU-AIACT-73-widespread", 2, "calendar_days", "after", "awareness", "provider")
EU_NIS2_EARLY = ("EU-NIS2-23-early", 24, "hours", "after", "awareness", "essential_entity")
EU_NIS2_NOTIF = ("EU-NIS2-23-notification", 72, "hours", "after", "awareness", "essential_entity")
EU_DORA_INITIAL_CLASS = ("EU-DORA-19-initial", 4, "hours", "after", "classification_as_major", "financial_entity")
EU_DORA_INITIAL_CAP = ("EU-DORA-19-initial-cap", 24, "hours", "after", "awareness", "financial_entity")
EU_DORA_INTERMEDIATE = ("EU-DORA-19-intermediate", 72, "hours", "after", "initial_notification", "financial_entity")
EU_GDPR_33 = ("EU-GDPR-33", 72, "hours", "after", "awareness", "controller")

# APAC
SG_MAS_TRM = ("SG-MAS-TRM", 1, "hours", "after", "discovery", "financial_institution")
SG_MAS_ROOTCAUSE = ("SG-MAS-rootcause", 14, "calendar_days", "after", "discovery", "financial_institution")
IN_CERTIN = ("IN-CERTIN-2022", 6, "hours", "after", "noticing", "any_entity")

# North America
US_SEC_8K = ("US-SEC-8K-1.05", 4, "business_days", "after", "materiality_determination", "registrant")

# LATAM
BR_ANPD_15 = ("BR-ANPD-15-2024", 3, "business_days", "after", "knowledge_data_affected", "default")

ALL = [EU_AI_ACT_73_GENERAL, EU_AI_ACT_73_DEATH, EU_AI_ACT_73_WIDESPREAD,
       EU_NIS2_EARLY, EU_NIS2_NOTIF, EU_DORA_INITIAL_CLASS,
       EU_DORA_INITIAL_CAP, EU_DORA_INTERMEDIATE, EU_GDPR_33,
       SG_MAS_TRM, SG_MAS_ROOTCAUSE, IN_CERTIN, US_SEC_8K, BR_ANPD_15]

# Cobertura de subtipos del art. 73 medida repo a repo en este pase.
# Clave: repo -> subtipos del art. 73 que su codigo implementa.
ART73_SUBTYPES_REQUIRED = ("general_15d", "death_10d", "widespread_2d")
ART73_COVERAGE_MEASURED = {
    "CSOAI-ORG/agent-incident-relay-mcp": ("general_15d",),
    "CSOAI-ORG/ai-incident-reporting-mcp": ("general_15d",),
    "CVasilopoulos/dora-incident-desk": (),
    "NISD2/nis2-incident-notification-schema": (),
    "ToolOracle/incidentoracle": (),
    "Ansvar-Systems/incident-reporting-navigator-skill": (),
}

# Cuerpos de licencia leidos POR BYTES en este pase.
LICENCE_BYTES_MEASURED = {
    "CSOAI-ORG/agent-incident-relay-mcp": 734,
    "CSOAI-ORG/ai-incident-reporting-mcp": 1090,
    "CVasilopoulos/dora-incident-desk": 1078,
    "NISD2/nis2-incident-notification-schema": 3133,
    "Ansvar-Systems/incident-reporting-navigator-skill": 1272,
    "ToolOracle/incidentoracle": 214,
}

# El cuerpo mutilado, transcrito para la asercion (hecho sobre el fichero,
# no expresion reutilizable: son las dos frases que SOBREVIVEN de un MIT).
INCIDENTORACLE_LICENCE = (
    "MIT License\n"
    "Copyright (c) 2026 FeedOracle Technologies\n"
    "Permission is hereby granted, free of charge, to any person obtaining a "
    "copy of this software.\n"
    'THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND.\n'
)

# Censo de repos del plano (search/repositories, este pase).
CENSUS = {
    "ai act article 73 incident": 3,
    "serious incident reporting ai act": 3,
    "nis2 incident reporting": 21,
    "dora incident reporting": 25,
    "dora ict incident": 12,
    "incident reporting deadline": 22,
    "ai act article 12 logging": 14,     # control positivo del pase 51
    "audit log": 26382,                  # control positivo amplio
    "ZZQX-palabra-inventada-incidente": 0,
    "qqxz-no-existe-notificacion-grave": 0,
}

# Sonda de red de este pase.
RAW_PROBE_REAL = [200] * 10
RAW_PROBE_INVENTED = [404] * 3
GITHUB_HEAD_PROBE_REAL = [403] * 15
GITHUB_HEAD_PROBE_INVENTED = [403]
