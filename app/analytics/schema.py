from pydantic import BaseModel
from datetime import date


class AnalyticsRecord(BaseModel):
    # Meta
    case_id: str
    date: date
    region: str

    # Kontext
    context_primary: str
    context_subdomain: str | None

    # Diskriminierungsarten (Dummy-Variablen)
    disc_rassismus: int
    disc_religion: int
    disc_geschlecht: int
    disc_antisemitismus: int
    disc_ableismus: int
    disc_queer: int
    disc_klasse: int
    disc_alter: int

    # Rassismusformen (Dummy-Variablen)
    racism_anti_schwarz: int
    racism_antimuslimisch: int
    racism_antiasiatisch: int
    racism_antislawisch: int
    racism_anti_roma: int
    racism_unspezifisch: int

    # Identitätsmerkmale
    id_schwarz: int
    id_religion: int
    id_geschlecht: int
    id_behinderung: int
    id_queer: int
    id_klasse: int
    id_alter: int
    id_count: int

    # Intersektionalität
    is_intersectional: int

    # Recht
    agg_relevant: int
    ladg_checked: int
    ladg_applicability: str
