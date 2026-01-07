from datetime import date
from app.analytics.schema import AnalyticsRecord
from app.chains.schema import (
    CaseOutput,
    DiscriminationCategory,
    RacismSubtype,
    IdentityMarker,
)


def _has(item, collection):
    return 1 if item in collection else 0


def case_output_to_analytics(case: CaseOutput) -> AnalyticsRecord:
    ids = case.identity_markers
    id_count = len(ids)

    return AnalyticsRecord(
        case_id=case.meta.case_id,
        date=date.today(),
        region=case.region.value,

        context_primary=case.context.primary_domain.value,
        context_subdomain=case.context.subdomain,

        # Diskriminierung
        disc_rassismus=_has(DiscriminationCategory.RASSISMUS, case.discrimination_categories),
        disc_religion=_has(DiscriminationCategory.RELIGIONSFEINDLICHKEIT, case.discrimination_categories),
        disc_geschlecht=_has(DiscriminationCategory.GESCHLECHT, case.discrimination_categories),
        disc_antisemitismus=_has(DiscriminationCategory.ANTISEMITISMUS, case.discrimination_categories),
        disc_ableismus=_has(DiscriminationCategory.ABLEISMUS, case.discrimination_categories),
        disc_queer=_has(DiscriminationCategory.QUEERFEINDLICHKEIT, case.discrimination_categories),
        disc_klasse=_has(DiscriminationCategory.KLASSISMUS, case.discrimination_categories),
        disc_alter=_has(DiscriminationCategory.ALTERSDISKRIMINIERUNG, case.discrimination_categories),

        # Rassismusformen
        racism_anti_schwarz=_has(RacismSubtype.ANTI_SCHWARZ, case.racism_subtypes),
        racism_antimuslimisch=_has(RacismSubtype.ANTIMUSLIMISCH, case.racism_subtypes),
        racism_antiasiatisch=_has(RacismSubtype.ANTIASIATISCH, case.racism_subtypes),
        racism_antislawisch=_has(RacismSubtype.ANTISLAWISCH, case.racism_subtypes),
        racism_anti_roma=_has(RacismSubtype.ANTI_ROMA, case.racism_subtypes),
        racism_unspezifisch=_has(RacismSubtype.UNSPEZIFISCH, case.racism_subtypes),

        # Identitätsmerkmale
        id_schwarz=_has(IdentityMarker.SCHWARZ, ids),
        id_religion=_has(IdentityMarker.RELIGION, ids),
        id_geschlecht=_has(IdentityMarker.GESCHLECHT, ids),
        id_behinderung=_has(IdentityMarker.BEHINDERUNG, ids),
        id_queer=_has(IdentityMarker.SEXUELLE_IDENTITAET, ids),
        id_klasse=_has(IdentityMarker.SOZIALE_HERKUNFT, ids),
        id_alter=_has(IdentityMarker.ALTER, ids),
        id_count=id_count,

        # Intersektionalität
        is_intersectional=1 if case.intersectionality.is_intersectional else 0,

        # Recht
        agg_relevant=1 if case.legal_assessment.AGG.relevance != "unklar" else 0,
        ladg_checked=1,
        ladg_applicability=case.legal_assessment.LADG.applicability,
    )
