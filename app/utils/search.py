from sqlalchemy import or_


def apply_search(
    query,
    model,
    search_term: str,
    search_fields: list
):
    """
    Generic Search Utility
    """

    if not search_term:
        return query

    filters = []

    for field in search_fields:

        if hasattr(model, field):

            filters.append(
                getattr(
                    model,
                    field
                ).ilike(
                    f"%{search_term}%"
                )
            )

    return query.filter(
        or_(*filters)
    )