from enum import Enum
from typing import List, Optional
from pydantic import BaseModel, Field
from datetime import datetime
import uuid


class ContextDomain(str, Enum):
    BILDUNG = "bildung"
    ARBEITSMARKT = "arbeitsmarkt"
    GESUNDHEITSWESEN = "gesundheitswesen"
    POLIZEI_JUSTIZ = "polizei_justiz"
    WOHNUNGSMARKT = "wohnungsmarkt"
    OEFFENTLICHER_RAUM = "oeffentlicher_raum"
    DIGITALE_RAEUME = "digitale_raeume"
    BEHOERDEN_VERWALTUNG = "behoerden_verwaltung"
    UNKLAR = "unklar"


class ContextInfo(BaseModel):
    primary_domain: ContextDomain
    subdomain: Optional[str] = Field(default=None)
    signals: List[str] = Field(default_factory=list)
    confidence: str = Field(default="mittel")


class RegionValue(str, Enum):
    BERLIN = "Berlin"
    ANDERES_BUNDESLAND = "anderes_Bundesland"
    UNBEKANNT = "unbekannt"


class RegionInfo(BaseModel):
    value: RegionValue
    derived_from: str
    note: Optional[str] = None


class DiscriminationCategory(str, Enum):
    GESCHLECHT = "geschlecht"
    RASSISMUS = "rassismus"
    ANTISEMITISMUS = "antisemitismus"
    SEXISMUS_MISOGYNIE = "sexismus_misogynie"
    KLASSISMUS = "klassismus"
    ABLEISMUS = "ableismus"
    QUEERFEINDLICHKEIT = "queerfeindlichkeit"
    ALTERSDISKRIMINIERUNG = "altersdiskriminierung"
    RELIGIONSFEINDLICHKEIT = "religionsfeindlichkeit"


class RacismSubtype(str, Enum):
    ANTI_SCHWARZ = "anti_schwarz"
    ANTIMUSLIMISCH = "antimuslimisch"
    ANTIASIATISCH = "antiasiatisch"
    ANTISLAWISCH = "antislawisch"
    ANTI_ROMA = "anti_roma"
    UNSPEZIFISCH = "unspezifisch"


class IdentityMarker(str, Enum):
    GESCHLECHT = "geschlecht"
    SCHWARZ = "schwarz"
    RELIGION = "religion"
    SOZIALE_HERKUNFT = "soziale_herkunft"
    BEHINDERUNG = "behinderung"
    SEXUELLE_IDENTITAET = "sexuelle_identitaet"
    ALTER = "alter"


class IntersectionalityInfo(BaseModel):
    is_intersectional: bool
    combination: List[IdentityMarker] = Field(default_factory=list)
    additional_markers: List[IdentityMarker] = Field(default_factory=list)
    rationale: str


class AGGAssessment(BaseModel):
    checked: bool = True
    relevance: str
    reasoning: str
    paragraphs: List[str] = Field(default_factory=list)


class LADGAssessment(BaseModel):
    checked: bool = True
    applicability: str
    region_condition: str = "Gilt ausschließlich im Land Berlin"
    reasoning: str
    paragraphs: List[str] = Field(default_factory=list)


class LegalAssessment(BaseModel):
    AGG: AGGAssessment
    LADG: LADGAssessment


class SafetyAndLimits(BaseModel):
    language_sanitized: bool = True
    no_legal_advice: bool = True
    human_in_the_loop: str = "Dieses System ersetzt keine persönliche Beratung."


class MetaInfo(BaseModel):
    case_id: str = Field(default_factory=lambda: str(uuid.uuid4()))
    timestamp: datetime = Field(default_factory=datetime.utcnow)
    confidence_level: str = "mittel"


class CaseOutput(BaseModel):
    meta: MetaInfo
    context: ContextInfo
    region: RegionInfo
    discrimination_categories: List[DiscriminationCategory]
    racism_subtypes: List[RacismSubtype] = Field(default_factory=list)
    identity_markers: List[IdentityMarker]
    intersectionality: IntersectionalityInfo
    summary_empathic: str
    next_steps: List[str]
    legal_assessment: LegalAssessment
    safety_and_limits: SafetyAndLimits
