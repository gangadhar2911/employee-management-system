from math import ceil


def paginate(
    query,
    page: int = 1,
    size: int = 10
):
    total_records = query.count()

    total_pages = ceil(
        total_records / size
    ) if total_records > 0 else 1

    data = (
        query
        .offset((page - 1) * size)
        .limit(size)
        .all()
    )

    return {
        "status": True,
        "total_records": total_records,
        "total_pages": total_pages,
        "current_page": page,
        "page_size": size,
        "data": data
    }