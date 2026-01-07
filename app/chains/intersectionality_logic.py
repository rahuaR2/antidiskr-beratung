from app.chains.schema import IdentityMarker, IntersectionalityInfo


def build_intersectionality(
    identity_markers: list[IdentityMarker]
) -> IntersectionalityInfo:
    """
    Regelbasierte Intersektionalitätslogik:
    - intersektional = True, wenn >= 2 Identitätsmerkmale vorliegen
    - Kombination = erste zwei Marker
    - weitere Marker = on top
    """

    if not identity_markers or len(identity_markers) < 2:
        return IntersectionalityInfo(
            is_intersectional=False,
            combination=[],
            additional_markers=[],
            rationale="Es liegt weniger als zwei relevante Identitätsmerkmale vor."
        )

    combination = identity_markers[:2]
    additional = identity_markers[2:]

    return IntersectionalityInfo(
        is_intersectional=True,
        combination=combination,
        additional_markers=additional,
        rationale=(
            "Die Diskriminierung betrifft mehrere Identitätsmerkmale gleichzeitig, "
            "die in ihrer Wirkung nicht getrennt voneinander zu betrachten sind."
        )
    )

