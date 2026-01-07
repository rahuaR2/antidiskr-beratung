from app.chains.schema import (
    CaseOutput,
    MetaInfo,
    RegionInfo,
    RegionValue,
    LegalAssessment,
    AGGAssessment,
    LADGAssessment,
    SafetyAndLimits,
)


def build_case_output(
    *,
    context,
    discrimination,
    intersectionality,
    legal_result,
    care_text,
    region_value=RegionValue.UNBEKANNT,
):
    """
    Bündelt alle Teilergebnisse zu einem finalen CaseOutput.
    """

    legal_assessment = LegalAssessment(
        AGG=AGGAssessment(
            relevance="moeglich",
            reasoning=legal_result["result"],
            paragraphs=[]
        ),
        LADG=LADGAssessment(
            applicability="ortsabhaengig",
            reasoning=legal_result["result"],
            paragraphs=[]
        ),
    )

    return CaseOutput(
        meta=MetaInfo(),
        context=context,
        region=RegionInfo(
            value=region_value,
            derived_from="inference"
        ),
        discrimination_categories=discrimination.discrimination_categories,
        racism_subtypes=discrimination.racism_subtypes,
        identity_markers=discrimination.identity_markers,
        intersectionality=intersectionality,
        summary_empathic=care_text.get("validation", ""),
        next_steps=[
            care_text.get("next_steps", "")
        ],
        legal_assessment=legal_assessment,
        safety_and_limits=SafetyAndLimits(),
    )
